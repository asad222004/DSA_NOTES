"""
LifeLink - A Fair and Expiry-Aware Multi-Hospital Blood Allocation System
=========================================================================
Academic simulation / decision-support project (NOT for real clinical use).

HOW TO RUN
    python lifelink.py                     (demos + strategy comparison)
    python lifelink.py --stress            (big dataset speed test)
    python lifelink.py --stress --memory   (also measures peak memory)

DSA USED (say this in your viva)
    Priority queue (max-heap)  -> critical requests are served first     (heapq)
    Weighted graph             -> hospitals = nodes, roads = edges       (dict of dicts)
    Dijkstra's algorithm       -> fastest transfer route                 (heapq)
    Hash map (dict)            -> stock lookup by hospital + blood type, compatibility table
    Min-heap                   -> unit closest to expiry is always on top
    Greedy algorithm           -> each unit goes to the best-scoring option, with constraints
    Deque (linked blocks)      -> bounded request history
    Memoization (dict cache)   -> reuse Dijkstra result until a road changes

SPEED / MEMORY IMPROVEMENTS (so it works on large data)
    1. A blood unit is just a tuple (expiry_day, unit_id)  -> no heavy objects.
    2. Dijkstra stops at the request deadline (no need to explore farther).
    3. Only the K nearest hospitals that HAVE stock are scored (K = max_candidates).
    4. Heap top = nearest-expiry unit, so "peek" is O(1) and "issue" is O(log n).
    5. Expired units are removed only from the top of each heap (lazy purge).
    6. History is a deque with maxlen -> memory never grows without limit.
    7. Dijkstra results are cached until a road is blocked or reopened.
"""

import argparse
import heapq
import random
import time
from collections import Counter, deque, namedtuple

# ----------------------------------------------------------------------------
# 1. CONSTANT TABLES (hash maps)
# ----------------------------------------------------------------------------
BLOOD_TYPES = ["O-", "O+", "A-", "A+", "B-", "B+", "AB-", "AB+"]

# Hash map: patient blood group -> donor groups that are medically compatible
CAN_RECEIVE_FROM = {
    "O-":  ("O-",),
    "O+":  ("O+", "O-"),
    "A-":  ("A-", "O-"),
    "A+":  ("A+", "A-", "O+", "O-"),
    "B-":  ("B-", "O-"),
    "B+":  ("B+", "B-", "O+", "O-"),
    "AB-": ("AB-", "A-", "B-", "O-"),
    "AB+": ("AB+", "AB-", "A+", "A-", "B+", "B-", "O+", "O-"),
}

# How precious a blood group is when used as a DONOR for another group.
RARITY = {"O-": 10, "AB-": 6, "B-": 6, "A-": 5, "AB+": 3, "B+": 3, "A+": 1, "O+": 1}

ROUTINE, URGENT, CRITICAL = 1, 2, 3
URGENCY_NAME = {ROUTINE: "ROUTINE", URGENT: "URGENT", CRITICAL: "CRITICAL"}

# Scoring weights (lower score = better choice). Tune these in your report.
TIME_WEIGHT = {ROUTINE: 1.0, URGENT: 2.0, CRITICAL: 4.0}  # urgent -> speed matters more
W_EXPIRY = 1.5            # penalty per day of remaining shelf life (prefers old units)
W_RARE = 4.0              # penalty for spending a rare group on a different group
W_SAFETY = 20.0           # penalty per unit that would fall below hospital safe stock
CRITICAL_SAFETY_RELIEF = 0.25   # critical patients may dip into safety stock

Allocation = namedtuple(
    "Allocation",
    "unit_id donor hospital expiry days_left minutes path stock_after threshold")
Result = namedtuple("Result", "request allocations shortage")


class Request:
    __slots__ = ("req_id", "hospital", "blood", "units", "urgency", "deadline")

    def __init__(self, req_id, hospital, blood, units, urgency, deadline):
        self.req_id, self.hospital, self.blood = req_id, hospital, blood
        self.units, self.urgency, self.deadline = units, urgency, deadline


# ----------------------------------------------------------------------------
# 2. THE SYSTEM
# ----------------------------------------------------------------------------
class LifeLink:
    def __init__(self, strategy="balanced", max_candidates=8, history_size=1000):
        self.strategy = strategy            # "balanced" (LifeLink) or "fast" (baseline)
        self.max_candidates = max_candidates
        self.today = 0
        self.graph = {}                     # hospital -> {neighbour: minutes}
        self.min_safe = {}                  # hospital -> minimum safe stock
        self.stock = {}                     # hospital -> {blood: min-heap of (expiry, id)}
        self.closed_roads = {}              # (a, b) -> minutes (so we can reopen)
        self.queue = []                     # max-heap of pending requests
        self.unmet = []                     # leftovers that could not be served
        self.history = deque(maxlen=history_size)
        self._route_cache = {}
        self._next_unit = 0
        self._seq = 0
        self.stats = Counter()

    # ---- admin functions ----------------------------------------------------
    def add_hospital(self, name, min_safe=2):
        self.graph[name] = {}
        self.min_safe[name] = min_safe
        self.stock[name] = {b: [] for b in BLOOD_TYPES}

    def add_road(self, a, b, minutes):
        self.graph[a][b] = minutes
        self.graph[b][a] = minutes
        self._route_cache.clear()

    def block_road(self, a, b):
        """Emergency: road closed -> remove edge, old routes are no longer valid."""
        self.closed_roads[(a, b)] = self.graph[a].pop(b)
        self.graph[b].pop(a)
        self._route_cache.clear()

    def open_road(self, a, b):
        self.add_road(a, b, self.closed_roads.pop((a, b)))

    def add_unit(self, hospital, blood, expiry_day):
        if expiry_day <= self.today:
            return None                     # already expired, reject
        self._next_unit += 1
        heapq.heappush(self.stock[hospital][blood], (expiry_day, self._next_unit))
        return self._next_unit

    def count(self, hospital, blood):
        return len(self.stock[hospital][blood])

    def advance_day(self, days=1):
        """Move time forward; expired units sit on top of their min-heap, pop them."""
        self.today += days
        for inv in self.stock.values():
            for heap in inv.values():
                while heap and heap[0][0] <= self.today:
                    heapq.heappop(heap)
                    self.stats["wasted"] += 1

    # ---- requests -------------------------------------------------------------
    def submit_request(self, hospital, blood, units, urgency, deadline):
        self._seq += 1
        req = Request(self._seq, hospital, blood, units, urgency, deadline)
        # heapq is a MIN-heap, so negate urgency to make a MAX-heap on urgency.
        # Ties: tighter deadline first, then first-come-first-served.
        heapq.heappush(self.queue, (-urgency, deadline, self._seq, req))
        return self._seq

    def retry_unmet(self):
        """Re-queue leftovers (call after new stock arrives or a road reopens)."""
        for r in self.unmet:
            self.submit_request(r.hospital, r.blood, r.units, r.urgency, r.deadline)
        self.unmet.clear()

    def process_all(self):
        results = []
        while self.queue:
            req = heapq.heappop(self.queue)[3]
            res = self._serve(req)
            results.append(res)
            self.history.append((self.today, req.req_id, req.blood,
                                 req.units - res.shortage, res.shortage))
        return results

    # ---- Dijkstra (with deadline cut-off + cache) -----------------------------
    def _routes(self, source, limit):
        key = (source, limit)
        hit = self._route_cache.get(key)
        if hit:
            return hit
        dist, parent, order, done = {source: 0}, {source: None}, [], set()
        pq = [(0, source)]
        while pq:
            d, u = heapq.heappop(pq)
            if u in done:
                continue                    # stale entry (lazy deletion)
            done.add(u)
            order.append(u)                 # hospitals in increasing travel time
            for v, w in self.graph[u].items():
                nd = d + w
                if nd <= limit and nd < dist.get(v, 1e18):
                    dist[v], parent[v] = nd, u
                    heapq.heappush(pq, (nd, v))
        if len(self._route_cache) > 256:    # keep memory bounded
            self._route_cache.clear()
        self._route_cache[key] = (dist, parent, order)
        return dist, parent, order

    # ---- greedy allocation ------------------------------------------------------
    def _nearest_with_stock(self, order, donors, k):
        found = []
        for h in order:
            inv = self.stock[h]
            if any(inv[d] for d in donors):
                found.append(h)
                if len(found) >= k:
                    break
        return found

    def _best_unit(self, hospitals, dist, req):
        """Score every (hospital, donor group) option; lowest score wins."""
        best = None
        tw = TIME_WEIGHT[req.urgency]
        for h in hospitals:
            inv = self.stock[h]
            t = dist[h]
            for d in CAN_RECEIVE_FROM[req.blood]:
                heap = inv[d]
                if not heap:
                    continue
                days_left = heap[0][0] - self.today       # O(1) peek at nearest expiry
                if self.strategy == "fast":
                    score = t + days_left * 0.001          # baseline: nearest only
                else:
                    score = t * tw + days_left * W_EXPIRY
                    if d != req.blood:                     # rare-blood preservation
                        score += W_RARE * RARITY[d]
                    shortfall = self.min_safe[h] - (len(heap) - 1)
                    if shortfall > 0:                      # fairness / safe stock
                        pen = W_SAFETY * shortfall
                        if req.urgency == CRITICAL:
                            pen *= CRITICAL_SAFETY_RELIEF
                        score += pen
                if best is None or score < best[0]:
                    best = (score, h, d)
        return best

    def _serve(self, req):
        dist, parent, order = self._routes(req.hospital, req.deadline)
        donors = CAN_RECEIVE_FROM[req.blood]
        hospitals = self._nearest_with_stock(order, donors, self.max_candidates)
        widened, allocs, paths = False, [], {}
        while len(allocs) < req.units:
            best = self._best_unit(hospitals, dist, req)
            if best is None:
                if widened:
                    break                                   # nothing left in reach
                hospitals = self._nearest_with_stock(order, donors, len(order))
                widened = True
                continue
            _, h, d = best
            expiry, uid = heapq.heappop(self.stock[h][d])   # issue the unit
            left = len(self.stock[h][d])
            if h not in paths:                              # rebuild path from parents
                p, node = [], h
                while node is not None:
                    p.append(node)
                    node = parent[node]
                paths[h] = tuple(p)                         # supplier -> requester
            allocs.append(Allocation(uid, d, h, expiry, expiry - self.today,
                                     dist[h], paths[h], left, self.min_safe[h]))
            self.stats["served"] += 1
            self.stats["minutes"] += dist[h]
            if left < self.min_safe[h]:
                self.stats["safety_breaches"] += 1
            if d == "O-" and req.blood != "O-":
                self.stats["rare_misuse"] += 1
        shortage = req.units - len(allocs)
        if shortage:
            self.unmet.append(Request(req.req_id, req.hospital, req.blood, shortage,
                                      req.urgency, req.deadline))
        return Result(req, allocs, shortage)

    # ---- explainable output -------------------------------------------------------
    def explain(self, res):
        r = res.request
        lines = [f"Request #{r.req_id}: {r.units} x {r.blood} for {r.hospital} "
                 f"[{URGENCY_NAME[r.urgency]}, deadline {r.deadline} min]"]
        groups = {}
        for a in res.allocations:
            groups.setdefault(a.hospital, []).append(a)
        for h, items in groups.items():
            kinds = ", ".join(f"{n} x {b}" for b, n in Counter(a.donor for a in items).items())
            a0 = items[0]
            route = "own stock" if a0.minutes == 0 else \
                f"{a0.minutes} min via {' -> '.join(a0.path)}"
            soon = min(a.days_left for a in items)
            low = min(a.stock_after for a in items)
            safe = "stays above" if low >= a0.threshold else "drops BELOW (emergency override)"
            lines.append(f"  - {h} supplies {kinds}: travel {route}; nearest-expiry unit "
                         f"expires in {soon} day(s); remaining stock {low} {safe} "
                         f"the safe level of {a0.threshold}.")
        if any(a.donor == "O-" for a in res.allocations) and r.blood != "O-":
            lines.append("  - Note: O- was used for a non-O- patient because no better "
                         "option was in reach.")
        if res.shortage:
            lines.append(f"  - SHORTAGE: {res.shortage} unit(s) cannot be delivered within "
                         f"the deadline. Request kept pending.")
        return "\n".join(lines)


# ----------------------------------------------------------------------------
# 3. DEMO SCENARIOS (taken from the project report)
# ----------------------------------------------------------------------------
def demo_world(strategy):
    s = LifeLink(strategy)
    for name, safe in (("Requester", 0), ("A", 2), ("B", 2), ("C", 2)):
        s.add_hospital(name, safe)
    for a, b, m in (("Requester", "A", 8), ("Requester", "C", 10), ("Requester", "B", 15),
                    ("A", "C", 4), ("B", "C", 6)):
        s.add_road(a, b, m)
    # (expiry day, number of O- units)
    lots = {"A": [(20, 2)], "B": [(2, 3), (30, 5)], "C": [(3, 2), (25, 1)]}
    for h, items in lots.items():
        for expiry, n in items:
            for _ in range(n):
                s.add_unit(h, "O-", expiry)
    return s


def run_demos():
    print("=" * 72)
    print("DEMO 1: report example - urgent request for 2 x O-")
    print("=" * 72)
    for strategy in ("fast", "balanced"):
        s = demo_world(strategy)
        s.submit_request("Requester", "O-", 2, URGENT, deadline=20)
        print(f"\n[{strategy.upper()} strategy]")
        for res in s.process_all():
            print(s.explain(res))

    print("\n" + "=" * 72)
    print("DEMO 2: road Requester-C closed -> route is recalculated")
    print("=" * 72)
    s = demo_world("balanced")
    s.block_road("Requester", "C")
    s.submit_request("Requester", "O-", 2, URGENT, deadline=20)
    for res in s.process_all():
        print(s.explain(res))

    print("\n" + "=" * 72)
    print("DEMO 3: priority queue - arrival order vs. service order")
    print("=" * 72)
    s = demo_world("balanced")
    s.submit_request("Requester", "O-", 1, ROUTINE, 60)
    s.submit_request("Requester", "O-", 2, CRITICAL, 20)
    s.submit_request("Requester", "O-", 1, URGENT, 30)
    print("Arrived: #1 ROUTINE, #2 CRITICAL, #3 URGENT")
    print("Served :", " -> ".join(f"#{r.request.req_id} {URGENCY_NAME[r.request.urgency]}"
                                  for r in s.process_all()))


# ----------------------------------------------------------------------------
# 4. LARGE-DATA SIMULATION (fast vs balanced on identical data)
# ----------------------------------------------------------------------------
BLOOD_WEIGHTS = [7, 38, 6, 28, 2, 9, 1, 3]       # rough real-world share of each group
DEADLINE = {ROUTINE: 90, URGENT: 45, CRITICAL: 25}


def run_simulation(strategy, hospitals=60, days=30, req_per_day=40, seed=7):
    rng = random.Random(seed)       # same seed -> both strategies face identical events
    s = LifeLink(strategy)
    names = [f"H{i}" for i in range(hospitals)]
    for n in names:
        s.add_hospital(n, rng.randint(1, 3))
    for i in range(hospitals):                              # ring keeps graph connected
        s.add_road(names[i], names[(i + 1) % hospitals], rng.randint(4, 15))
    for _ in range(hospitals):                              # random shortcut roads
        a, b = rng.sample(names, 2)
        if b not in s.graph[a]:
            s.add_road(a, b, rng.randint(5, 25))
    for n in names:                                         # initial stock
        for b in rng.choices(BLOOD_TYPES, BLOOD_WEIGHTS, k=rng.randint(15, 30)):
            s.add_unit(n, b, rng.randint(1, 42))

    shortage = 0
    t0 = time.perf_counter()
    for _ in range(days):
        for n in names:                                     # daily donations
            for b in rng.choices(BLOOD_TYPES, BLOOD_WEIGHTS, k=rng.randint(0, 2)):
                s.add_unit(n, b, s.today + rng.randint(10, 42))
        for _ in range(req_per_day):                        # daily requests
            urg = rng.choices([ROUTINE, URGENT, CRITICAL], [60, 30, 10])[0]
            s.submit_request(rng.choice(names), rng.choices(BLOOD_TYPES, BLOOD_WEIGHTS)[0],
                             rng.randint(1, 4), urg, DEADLINE[urg])
        for res in s.process_all():
            shortage += res.shortage
        s.unmet.clear()
        s.advance_day()
    elapsed = time.perf_counter() - t0
    st = s.stats
    return {
        "Units served": st["served"],
        "Units not served (shortage)": shortage,
        "Units wasted (expired)": st["wasted"],
        "Avg travel time (min)": round(st["minutes"] / max(1, st["served"]), 2),
        "Hospitals pushed below safe stock": st["safety_breaches"],
        "O- given to non-O- patients": st["rare_misuse"],
        "Run time (s)": round(elapsed, 2),
    }


def compare(**kw):
    fast, bal = run_simulation("fast", **kw), run_simulation("balanced", **kw)
    print(f"{'Metric':<36}{'Fastest':>12}{'LifeLink':>12}")
    print("-" * 60)
    for k in fast:
        print(f"{k:<36}{fast[k]:>12}{bal[k]:>12}")


# ----------------------------------------------------------------------------
# 5. MAIN
# ----------------------------------------------------------------------------
if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--hospitals", type=int, default=60)
    ap.add_argument("--days", type=int, default=30)
    ap.add_argument("--requests", type=int, default=40, help="requests per day")
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--stress", action="store_true", help="run a very large dataset")
    ap.add_argument("--memory", action="store_true", help="measure peak memory (slower)")
    args = ap.parse_args()

    if not args.stress:
        run_demos()
        print("\n" + "=" * 72)
        print(f"STRATEGY COMPARISON: {args.hospitals} hospitals, {args.days} days, "
              f"{args.requests} requests/day")
        print("=" * 72)
        compare(hospitals=args.hospitals, days=args.days,
                req_per_day=args.requests, seed=args.seed)
    else:
        big = dict(hospitals=500, days=20, req_per_day=300, seed=args.seed)
        if args.memory:
            import tracemalloc
            tracemalloc.start()
        res = run_simulation("balanced", **big)
        print("STRESS TEST: 500 hospitals, 20 days, 6,000 requests")
        for k, v in res.items():
            print(f"  {k:<36}{v}")
        if args.memory:
            print(f"  Peak memory: {tracemalloc.get_traced_memory()[1] / 1e6:.1f} MB")
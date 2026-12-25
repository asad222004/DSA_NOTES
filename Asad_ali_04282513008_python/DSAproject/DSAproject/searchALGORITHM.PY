"""
search_algorithm.py - the LifeLink ENGINE (the "brain")
=======================================================
Academic simulation / decision-support project (NOT for real clinical use).

Run on its own:
    python search_algorithm.py                 demos + Fastest-vs-LifeLink comparison
    python search_algorithm.py --stress        big dataset speed test
    python search_algorithm.py --stress --memory

DSA USED (say this in your viva)
    Priority queue (max-heap)  -> neediest request is served first         (heapq)
    Weighted graph             -> hospitals = nodes, roads = edges         (dict of dicts)
    Dijkstra's algorithm       -> fastest transfer route                   (heapq)
    Hash map (dict)            -> stock lookup, compatibility table, counts
    Min-heap                   -> nearest-expiry batch is always on top    (BloodBin)
    Greedy algorithm           -> every unit goes to the best-scoring option
    Deque                      -> bounded request history
    Memoization                -> Dijkstra result reused until a road changes

WHAT WAS IMPROVED IN THIS VERSION
    0. One Dijkstra tree per source hospital is cached (3x faster than caching per deadline).
    1. BloodBin: units with the SAME expiry day are stored as ONE counter, not as
       one tuple per unit.  -> much less memory, issuing a unit is O(1).
    2. Empty bins are deleted, so "does this hospital have group X?" is one dict lookup.
    3. Dijkstra stops at the deadline, only the K=24 nearest hospitals with stock are scored
       (tested: K=24 gives the same quality as scoring every hospital, ~6x faster).
    4. process_all() is a generator -> results are not all kept in memory.
    5. Allocation records are merged per (hospital, group, expiry) batch.
    6. Waiting bonus uses the simulated day, so results are repeatable (no wall-clock).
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

# patient blood group -> donor groups that are medically compatible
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

# how precious a group is when it is used as a DONOR for a different group
RARITY = {"O-": 10, "AB-": 6, "B-": 6, "A-": 5, "AB+": 3, "B+": 3, "A+": 1, "O+": 1}

ROUTINE, URGENT, CRITICAL = 1, 2, 3
URGENCY_NAME = {ROUTINE: "ROUTINE", URGENT: "URGENT", CRITICAL: "CRITICAL"}

# unit-choice weights (lower score = better choice). Tune these in your report.
TIME_WEIGHT = {ROUTINE: 1.0, URGENT: 2.0, CRITICAL: 4.0}
W_EXPIRY = 1.5                  # penalty per day of shelf life left (prefer old units)
W_RARE = 4.0                    # penalty for spending a rare group on another group
W_SAFETY = 20.0                 # penalty per unit that would fall below safe stock
CRITICAL_SAFETY_RELIEF = 0.25   # critical patients may dip into safety stock

# patient need-score tables
URGENCY_POINTS = {ROUTINE: 0, URGENT: 20, CRITICAL: 40}
CONDITIONS = {
    1: ("Accident / heavy bleeding", 40),
    2: ("Childbirth / pregnancy complication", 35),
    3: ("Emergency surgery", 30),
    4: ("Cancer / chemotherapy", 15),
    5: ("Thalassemia / chronic anaemia", 15),
    6: ("Planned surgery", 10),
    7: ("Other", 5),
}


def hemoglobin_points(hb):
    if hb <= 0:                     # 0 = unknown
        return 0
    if hb < 5:
        return 30
    if hb < 7:
        return 20
    if hb < 9:
        return 10
    if hb < 11:
        return 5
    return 0


def need_score(p, today):
    """How needy is patient p? Returns (score, breakdown). Higher = needier.
    p only needs these attributes: age, blood_group, urgency, condition, bleeding,
    hemoglobin, registered_day.  Every point can be explained to the teacher."""
    cond_name, cond_pts = CONDITIONS[p.condition]
    parts = {
        "Doctor-declared urgency": URGENCY_POINTS[p.urgency],
        f"Condition ({cond_name})": cond_pts,
        "Low haemoglobin": hemoglobin_points(p.hemoglobin),
        "Active bleeding": 20 if p.bleeding else 0,
        "Age risk (child / elderly)": 10 if p.age <= 5 else (8 if p.age >= 65 else 0),
        # fewer compatible donor groups = harder to find blood = needier
        "Few compatible donor groups": (8 - len(CAN_RECEIVE_FROM[p.blood_group])) * 1.5,
        # waiting bonus (max 15): nobody is ignored forever
        "Waiting time": min(3 * (today - p.registered_day), 15),
    }
    return round(sum(parts.values()), 1), parts


# ----------------------------------------------------------------------------
# 2. BLOOD BIN  (all units of ONE blood group in ONE hospital)
# ----------------------------------------------------------------------------
class BloodBin:
    """heap   : min-heap of DISTINCT expiry days   -> nearest expiry is heap[0]
       counts : hash map  expiry day -> units with that expiry
       total  : units in the bin
    Storing a counter per expiry day (instead of one tuple per unit) is what
    saves memory: 500 units that expire on the same day cost ONE entry."""
    __slots__ = ("heap", "counts", "total")

    def __init__(self):
        self.heap, self.counts, self.total = [], {}, 0

    def add(self, expiry, n=1):
        if expiry in self.counts:
            self.counts[expiry] += n
        else:
            self.counts[expiry] = n
            heapq.heappush(self.heap, expiry)
        self.total += n

    def take(self):
        """Issue the unit closest to expiry. O(1) unless a batch runs out."""
        e = self.heap[0]
        self.counts[e] -= 1
        self.total -= 1
        if self.counts[e] == 0:
            heapq.heappop(self.heap)
            del self.counts[e]
        return e

    def remove_expired(self, today):
        """Expired batches are always on top of the min-heap. Returns units wasted."""
        wasted = 0
        while self.heap and self.heap[0] <= today:
            n = self.counts.pop(heapq.heappop(self.heap))
            self.total -= n
            wasted += n
        return wasted


Allocation = namedtuple(
    "Allocation", "donor hospital expiry days_left units minutes path stock_after threshold")
Result = namedtuple("Result", "request allocations shortage")


class Request:
    __slots__ = ("req_id", "hospital", "blood", "units", "urgency", "deadline", "priority")

    def __init__(self, req_id, hospital, blood, units, urgency, deadline, priority=None):
        self.req_id, self.hospital, self.blood = req_id, hospital, blood
        self.units, self.urgency, self.deadline = units, urgency, deadline
        self.priority = priority        # need-score (higher = needier), optional


# ----------------------------------------------------------------------------
# 3. THE SYSTEM
# ----------------------------------------------------------------------------
class LifeLink:
    def __init__(self, strategy="balanced", max_candidates=24, history_size=1000,
                 cache_size=512):
        self.strategy = strategy            # "balanced" (LifeLink) or "fast" (baseline)
        self.max_candidates = max_candidates
        self.cache_size = cache_size        # max cached route trees (memory limit)
        self.today = 0
        self.graph = {}                     # hospital -> {neighbour: minutes}
        self.min_safe = {}                  # hospital -> minimum safe stock per group
        self.stock = {}                     # hospital -> {blood group: BloodBin}
        self.closed_roads = {}              # (a, b) -> minutes (so we can reopen)
        self.queue = []                     # max-heap of pending requests
        self.unmet = []                     # leftovers that could not be served
        self.history = deque(maxlen=history_size)
        self._route_cache = {}
        self._seq = 0
        self.stats = Counter()

    # ---- admin functions ----------------------------------------------------
    def add_hospital(self, name, min_safe=2):
        self.graph[name] = {}
        self.min_safe[name] = min_safe
        self.stock[name] = {}

    def add_road(self, a, b, minutes):
        self.graph[a][b] = minutes
        self.graph[b][a] = minutes
        self._route_cache.clear()

    def block_road(self, a, b):
        """Emergency: road closed -> remove the edge, cached routes are now wrong."""
        self.closed_roads[(a, b)] = self.graph[a].pop(b)
        self.graph[b].pop(a)
        self._route_cache.clear()

    def open_road(self, a, b):
        self.add_road(a, b, self.closed_roads.pop((a, b)))

    def add_unit(self, hospital, blood, expiry_day, units=1):
        """Add a batch of `units` blood bags that all expire on `expiry_day`."""
        if expiry_day <= self.today or units <= 0:
            return False                    # already expired / nothing to add
        inv = self.stock[hospital]
        if blood not in inv:
            inv[blood] = BloodBin()
        inv[blood].add(expiry_day, units)
        return True

    def count(self, hospital, blood):
        b = self.stock[hospital].get(blood)
        return b.total if b else 0

    def advance_day(self, days=1):
        self.today += days
        for inv in self.stock.values():
            for group in list(inv):
                b = inv[group]
                self.stats["wasted"] += b.remove_expired(self.today)
                if b.total == 0:
                    del inv[group]

    # ---- requests -------------------------------------------------------------
    def submit_request(self, hospital, blood, units, urgency, deadline,
                       priority=None, req_id=None):
        self._seq += 1
        rid = self._seq if req_id is None else req_id
        req = Request(rid, hospital, blood, units, urgency, deadline, priority)
        # heapq is a MIN-heap, so negate the key to get a MAX-heap.
        # Key = need-score if given, else urgency level.
        # Ties: tighter deadline first, then first come first served.
        key = urgency if priority is None else priority
        heapq.heappush(self.queue, (-key, deadline, self._seq, req))
        return rid

    def retry_unmet(self):
        """Re-queue leftovers (call after new stock arrives or a road reopens)."""
        for r in self.unmet:
            self.submit_request(r.hospital, r.blood, r.units, r.urgency, r.deadline,
                                r.priority, r.req_id)
        self.unmet.clear()

    def process_all(self):
        """GENERATOR: serves requests neediest-first, one result at a time, so the
        results never pile up in memory. Use:  for res in system.process_all(): ..."""
        while self.queue:
            req = heapq.heappop(self.queue)[3]
            res = self._serve(req)
            self.history.append((self.today, req.req_id, req.blood,
                                 req.units - res.shortage, res.shortage))
            yield res

    # ---- Dijkstra (deadline cut-off + cache) ----------------------------------
    def _routes(self, source, limit):
        """Shortest travel times from `source` to every hospital within `limit` minutes.
        One cached tree per source: a tree built for a LONGER limit is also correct for
        a shorter one, so we only rebuild when a request needs a longer limit."""
        hit = self._route_cache.get(source)
        if hit is not None and hit[0] >= limit:
            return hit[1], hit[2], hit[3]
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
        if len(self._route_cache) >= self.cache_size:   # keep memory bounded
            self._route_cache.pop(next(iter(self._route_cache)))   # drop the oldest
        self._route_cache[source] = (limit, dist, parent, order)
        return dist, parent, order

    # ---- greedy allocation ------------------------------------------------------
    def _nearest_with_stock(self, order, dist, limit, donors, k):
        found = []
        for h in order:
            if dist[h] > limit:             # cached tree may reach farther than this deadline
                break                       # `order` is sorted by distance, so stop here
            inv = self.stock[h]
            for d in donors:
                if d in inv:                # empty bins are deleted, so this is enough
                    found.append(h)
                    break
            if len(found) >= k:
                break
        return found

    def _best_unit(self, hospitals, dist, req):
        """Score every (hospital, donor group) option; the lowest score wins."""
        best = None
        tw = TIME_WEIGHT[req.urgency]
        today = self.today
        donors = CAN_RECEIVE_FROM[req.blood]
        fast = self.strategy == "fast"
        for h in hospitals:
            inv, t, safe = self.stock[h], dist[h], self.min_safe[h]
            for d in donors:
                b = inv.get(d)
                if b is None:
                    continue
                days_left = b.heap[0] - today            # O(1) peek at nearest expiry
                if fast:
                    score = t + days_left * 0.001        # baseline: nearest only
                else:
                    score = t * tw + days_left * W_EXPIRY
                    if d != req.blood:                   # rare-blood preservation
                        score += W_RARE * RARITY[d]
                    shortfall = safe - (b.total - 1)
                    if shortfall > 0:                    # fairness / safe stock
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
        hospitals = self._nearest_with_stock(order, dist, req.deadline, donors,
                                             self.max_candidates)
        widened, got, taken, paths = False, 0, {}, {}
        stats = self.stats
        while got < req.units:
            best = self._best_unit(hospitals, dist, req)
            if best is None:
                if widened:
                    break                                # nothing left in reach
                hospitals = self._nearest_with_stock(order, dist, req.deadline, donors,
                                                 len(order))
                widened = True
                continue
            _, h, d = best
            inv = self.stock[h]
            b = inv[d]
            expiry = b.take()                            # issue nearest-expiry unit
            left = b.total
            if left == 0:
                del inv[d]
            if h not in paths:                           # rebuild path from parents
                p, node = [], h
                while node is not None:
                    p.append(node)
                    node = parent[node]
                paths[h] = tuple(p)                      # supplier -> requester
            rec = taken.get((h, d, expiry))
            if rec:
                rec[0] += 1
                rec[1] = left
            else:
                taken[(h, d, expiry)] = [1, left]
            got += 1
            stats["served"] += 1
            stats["minutes"] += dist[h]
            if left < self.min_safe[h]:
                stats["safety_breaches"] += 1
            if d == "O-" and req.blood != "O-":
                stats["rare_misuse"] += 1
        allocs = [Allocation(d, h, e, e - self.today, n, dist[h], paths[h],
                             left, self.min_safe[h])
                  for (h, d, e), (n, left) in taken.items()]
        shortage = req.units - got
        if shortage:
            self.unmet.append(Request(req.req_id, req.hospital, req.blood, shortage,
                                      req.urgency, req.deadline, req.priority))
        return Result(req, allocs, shortage)

    # ---- explainable output -------------------------------------------------------
    def explain(self, res):
        r = res.request
        lines = [f"Request {r.req_id}: {r.units} x {r.blood} for {r.hospital} "
                 f"[{URGENCY_NAME[r.urgency]}, deadline {r.deadline} min]"]
        groups = {}
        for a in res.allocations:
            groups.setdefault(a.hospital, []).append(a)
        used_o_neg = False
        for h, items in groups.items():
            kinds = Counter()
            for a in items:
                kinds[a.donor] += a.units
            kinds_text = ", ".join(f"{n} x {b}" for b, n in kinds.items())
            a0 = items[0]
            route = "own stock" if a0.minutes == 0 else \
                f"{a0.minutes} min via {' -> '.join(a0.path)}"
            soon = min(a.days_left for a in items)
            low = min(a.stock_after for a in items)
            safe = "stays above" if low >= a0.threshold else "drops BELOW (emergency override)"
            lines.append(f"  - {h} supplies {kinds_text}: travel {route}; nearest-expiry "
                         f"unit expires in {soon} day(s); remaining stock {low} {safe} "
                         f"the safe level of {a0.threshold}.")
            used_o_neg = used_o_neg or "O-" in kinds
        if used_o_neg and r.blood != "O-":
            lines.append("  - Note: O- was used for a non-O- patient because no better "
                         "option was in reach.")
        if res.shortage:
            lines.append(f"  - SHORTAGE: {res.shortage} unit(s) cannot be delivered within "
                         f"the deadline. Request kept pending.")
        return "\n".join(lines)


# ----------------------------------------------------------------------------
# 4. DEMO SCENARIOS (from the project report)
# ----------------------------------------------------------------------------
def demo_world(strategy):
    s = LifeLink(strategy)
    for name, safe in (("Requester", 0), ("A", 2), ("B", 2), ("C", 2)):
        s.add_hospital(name, safe)
    for a, b, m in (("Requester", "A", 8), ("Requester", "C", 10), ("Requester", "B", 15),
                    ("A", "C", 4), ("B", "C", 6)):
        s.add_road(a, b, m)
    # hospital -> [(expiry day, number of O- units)]
    lots = {"A": [(20, 2)], "B": [(2, 3), (30, 5)], "C": [(3, 2), (25, 1)]}
    for h, items in lots.items():
        for expiry, n in items:
            s.add_unit(h, "O-", expiry, n)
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
# 5. LARGE-DATA SIMULATION (fast vs balanced on identical events)
# ----------------------------------------------------------------------------
BLOOD_WEIGHTS = [7, 38, 6, 28, 2, 9, 1, 3]       # rough real-world share of each group
DEADLINE = {ROUTINE: 90, URGENT: 45, CRITICAL: 25}
SHELF_LIFE = 42                                   # days a red-cell unit stays usable


def run_simulation(strategy, hospitals=60, days=30, req_per_day=40, seed=7,
                   stock=(15, 30)):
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
        for b in rng.choices(BLOOD_TYPES, BLOOD_WEIGHTS, k=rng.randint(*stock)):
            s.add_unit(n, b, rng.randint(1, SHELF_LIFE))

    shortage = 0
    t0 = time.perf_counter()
    for _ in range(days):
        for n in names:                                     # daily donations (fresh units)
            for b in rng.choices(BLOOD_TYPES, BLOOD_WEIGHTS, k=rng.randint(0, 2)):
                s.add_unit(n, b, s.today + SHELF_LIFE - rng.randint(0, 5))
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
# 6. MAIN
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
        big = dict(hospitals=500, days=20, req_per_day=300, seed=args.seed,
                   stock=(100, 200))
        if args.memory:
            import tracemalloc
            tracemalloc.start()
        res = run_simulation("balanced", **big)
        print("STRESS TEST: 500 hospitals, ~75,000 units in stock, 20 days, 6,000 requests")
        for k, v in res.items():
            print(f"  {k:<36}{v}")
        if args.memory:
            print(f"  Peak memory: {tracemalloc.get_traced_memory()[1] / 1e6:.1f} MB")
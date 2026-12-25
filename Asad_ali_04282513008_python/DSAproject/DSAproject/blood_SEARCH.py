"""
blood_search.py - MAIN PROGRAM (menu) of LifeLink
=================================================
Connects the three files:
    data_input.py        -> takes input and stores it (Database)
    search_algorithm.py  -> need score + the allocation engine (LifeLink)
    blood_search.py      -> this file: the menu and the "run allocation" step

Run:
    python blood_search.py                         interactive menu
    python blood_search.py --benchmark 200 5000    random data: 200 hospitals, 5000 patients
    python blood_search.py --benchmark 200 5000 --memory
"""

import argparse
import heapq
import random
import time
from collections import Counter

from datainput import (Database, Patient, ask_number, read_hospital, read_patient,
                       read_road)
from searchALGORITHM import (BLOOD_TYPES, BLOOD_WEIGHTS, DEADLINE, URGENCY_NAME,
                              LifeLink, need_score)

SHOW_LIMIT = 20          # never print more rows than this (keeps big data readable)

# =============================================================== display
def format_stock(stock):
    parts = []
    for group, lots in sorted(stock.items()):
        batches = ", ".join(f"{n} (exp. day {e})" for e, n in sorted(lots.items()))
        parts.append(f"{group}: {batches}")
    return "; ".join(parts) if parts else "(empty)"


def waiting_patients(db):
    """(score, -deadline, pid) for every patient who still needs blood."""
    return [(need_score(p, db.today)[0], -p.deadline_min, pid)
            for pid, p in db.patients.items() if p.status != "served"]


def show_all(db):
    print(f"\n=== DAY {db.today} ===")
    print(f"--- HOSPITALS ({len(db.hospitals)}) ---")
    for hid in list(db.hospitals)[:SHOW_LIMIT]:
        h = db.hospitals[hid]
        print(f"{hid}: {h['address']}, {h['distance_km']} km, safe stock {h['min_safe']}, "
              f"stock: {format_stock(h['stock'])}")
    if len(db.hospitals) > SHOW_LIMIT:
        print(f"... and {len(db.hospitals) - SHOW_LIMIT} more")
    print(f"\n--- ROADS ({len(db.roads)}) ---")
    for a, b, m in db.roads[:SHOW_LIMIT]:
        print(f"{a} <-> {b}: {m} min")
    if len(db.roads) > SHOW_LIMIT:
        print(f"... and {len(db.roads) - SHOW_LIMIT} more")

    rows = waiting_patients(db)
    print(f"\n--- PATIENTS WAITING ({len(rows)}), neediest first ---")
    # nlargest keeps only the top few: O(n log k) instead of sorting everything
    for rank, (score, _, pid) in enumerate(heapq.nlargest(SHOW_LIMIT, rows), 1):
        p = db.patients[pid]
        _, parts = need_score(p, db.today)
        why = ", ".join(f"{k} +{v}" for k, v in parts.items() if v)
        print(f"#{rank}  {pid} {p.name}, age {p.age}, {p.blood_group}, needs "
              f"{p.units_needed - p.units_supplied} unit(s) at {p.hospital_id}, within "
              f"{p.deadline_min} min -> NEED SCORE {score}\n      why: {why}")
    if len(rows) > SHOW_LIMIT:
        print(f"... and {len(rows) - SHOW_LIMIT} more")
    done = sum(1 for p in db.patients.values() if p.status == "served")
    print(f"\nAlready served: {done} patient(s)")


# =============================================================== allocation
def build_engine(db):
    """Copy the stored data into the engine (batches go in with ONE call each)."""
    system = LifeLink("balanced")
    system.today = db.today
    for hid, h in db.hospitals.items():
        system.add_hospital(hid, h["min_safe"])
    for a, b, m in db.roads:
        system.add_road(a, b, m)
    for hid, h in db.hospitals.items():
        for group, lots in h["stock"].items():
            for expiry, units in lots.items():
                system.add_unit(hid, group, expiry, units)
    return system


def run_allocation(db, show=SHOW_LIMIT):
    """Serve every waiting patient, neediest first. Prints the first `show` decisions."""
    system = build_engine(db)
    waiting = 0
    for pid, p in db.patients.items():
        if p.status == "served":
            continue
        waiting += 1
        score, _ = need_score(p, db.today)
        system.submit_request(p.hospital_id, p.blood_group, p.units_needed - p.units_supplied,
                              p.urgency, p.deadline_min, priority=score, req_id=pid)
    if not waiting:
        print("No patients are waiting.")
        return Counter()

    summary, shown = Counter(), 0
    print("\n=========== ALLOCATION RESULT ===========")
    for res in system.process_all():                # generator: one result at a time
        p = db.patients[res.request.req_id]
        p.units_supplied += res.request.units - res.shortage
        p.status = ("served" if p.units_supplied >= p.units_needed
                    else "partial" if p.units_supplied else "waiting")
        summary[p.status] += 1
        if shown < show:
            shown += 1
            print(f"\n[{p.name} | need score {res.request.priority} | "
                  f"{URGENCY_NAME[p.urgency]} | status: {p.status.upper()}]")
            print(system.explain(res))

    # write what is left in the engine back to the database
    for hid, h in db.hospitals.items():
        h["stock"] = {g: dict(b.counts) for g, b in system.stock[hid].items()}

    print(f"\nSUMMARY: {summary['served']} served, {summary['partial']} partly served, "
          f"{summary['waiting']} not served (of {waiting}). Units supplied: "
          f"{system.stats['served']}, avg travel {system.stats['minutes'] / max(1, system.stats['served']):.1f} min.")
    if waiting > shown:
        print(f"(Only the {shown} neediest decisions were printed.)")
    return summary


# =============================================================== menu actions
def advance_day(db):
    days = ask_number("How many days to move forward? ", minimum=1)
    wasted = db.advance_day(days)
    print(f"Now day {db.today}. Units that expired and were wasted: {wasted}")


# =============================================================== benchmark
def make_random_db(n_hosp, n_pat, seed=7):
    rng = random.Random(seed)
    db = Database()
    names = [f"H{i}" for i in range(n_hosp)]
    for n in names:
        db.add_hospital(n, "-", 0.0, rng.randint(1, 3))
        for _ in range(12):                                   # 12 batches per hospital
            db.add_stock(n, rng.choices(BLOOD_TYPES, BLOOD_WEIGHTS)[0],
                         rng.randint(3, 10), rng.randint(1, 42))
    for i in range(n_hosp):                                   # ring + shortcut roads
        db.roads.append([names[i], names[(i + 1) % n_hosp], rng.randint(4, 15)])
    for _ in range(n_hosp):
        a, b = rng.sample(names, 2)
        db.roads.append([a, b, rng.randint(5, 25)])
    for i in range(n_pat):
        urg = rng.choices([1, 2, 3], [60, 30, 10])[0]
        db.patients[f"P{i}"] = Patient(
            name=f"Patient{i}", age=rng.randint(1, 85), address="-",
            blood_group=rng.choices(BLOOD_TYPES, BLOOD_WEIGHTS)[0],
            units_needed=rng.randint(1, 4), urgency=urg, condition=rng.randint(1, 7),
            bleeding=rng.random() < 0.2, hemoglobin=rng.choice([0, 4.5, 6, 8, 10, 13]),
            hospital_id=rng.choice(names), deadline_min=DEADLINE[urg], registered_day=0,
            units_supplied=0, status="waiting")
    return db


def benchmark(n_hosp, n_pat, memory=False):
    if memory:
        import tracemalloc
        tracemalloc.start()
    t0 = time.perf_counter()
    db = make_random_db(n_hosp, n_pat)
    t1 = time.perf_counter()
    stock_units = sum(n for h in db.hospitals.values()
                      for lots in h["stock"].values() for n in lots.values())
    print(f"Created {n_hosp} hospitals, {stock_units} units in stock, "
          f"{len(db.roads)} roads, {n_pat} patients in {t1 - t0:.2f} s")
    run_allocation(db, show=3)
    t2 = time.perf_counter()
    print(f"Allocation of {n_pat} patients took {t2 - t1:.2f} s")
    if memory:
        print(f"Peak memory: {tracemalloc.get_traced_memory()[1] / 1e6:.1f} MB")


# =============================================================== main
def main():
    db = Database()
    db.load()
    actions = {"1": read_hospital, "2": read_road, "3": read_patient,
               "4": show_all, "5": run_allocation, "6": advance_day}
    while True:
        print("\n1. Add hospital\n2. Add road between hospitals\n3. Add patient request"
              "\n4. View hospitals and patient ranking\n5. Run allocation (neediest first)"
              "\n6. Move calendar forward (blood expires)\n7. Save and exit")
        choice = input("Choose: ").strip()
        if choice in actions:
            actions[choice](db)
        elif choice == "7":
            db.save()
            break
        else:
            print("Please choose 1 to 7.")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--benchmark", nargs=2, type=int, metavar=("HOSPITALS", "PATIENTS"))
    ap.add_argument("--memory", action="store_true")
    args = ap.parse_args()
    if args.benchmark:
        benchmark(*args.benchmark, memory=args.memory)
    else:
        main()

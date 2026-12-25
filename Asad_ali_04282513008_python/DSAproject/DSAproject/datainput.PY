"""
data_input.py - everything that TAKES INPUT and STORES DATA
===========================================================
Used by blood_search.py.  It does not run by itself.

Stored data (one Database object):
    today     : simulated day number (blood expires on absolute day numbers)
    hospitals : dict  id -> {address, distance_km, min_safe,
                             stock {blood group: {expiry_day: units}}}
    roads     : list  [hospital_a, hospital_b, minutes]
    patients  : dict  id -> Patient
Stock is kept as {expiry_day: units} (a hash map) so units that expire on the same
day are ONE number, not many separate records -> small memory, fast saving.
"""

import json
import os

from searchALGORITHM import BLOOD_TYPES, CONDITIONS, need_score

DATA_FILE = "lifelink_data.json"
FILE_VERSION = 2

URGENCY_MENU = "Doctor-declared urgency:  1 = Routine   2 = Urgent   3 = Critical"


# =============================================================== input helpers
def ask_number(prompt, number_type=int, minimum=0, maximum=None):
    """Keep asking until the user types a valid number in range."""
    while True:
        try:
            value = number_type(input(prompt))
            if value < minimum or (maximum is not None and value > maximum):
                raise ValueError
            return value
        except ValueError:
            limit = f"{minimum} to {maximum}" if maximum is not None else f"at least {minimum}"
            print(f"Please enter a valid number ({limit}).")


def ask_yes(prompt):
    return input(prompt + " (y/n): ").strip().lower() == "y"


def ask_blood_group(prompt):
    while True:
        group = input(prompt).strip().upper()
        if group in BLOOD_TYPES:
            return group
        print("Invalid blood group. Choose from:", ", ".join(BLOOD_TYPES))


def ask_hospital(db, prompt):
    shown = list(db.hospitals)[:20]
    more = f" ... (+{len(db.hospitals) - 20} more)" if len(db.hospitals) > 20 else ""
    print("Registered hospitals:", ", ".join(shown) + more)
    while True:
        hid = input(prompt).strip()
        if hid in db.hospitals:
            return hid
        print("Hospital not found. Choose one from the list above.")


# =============================================================== data classes
PATIENT_FIELDS = ("name", "age", "address", "blood_group", "units_needed", "urgency",
                  "condition", "bleeding", "hemoglobin", "hospital_id", "deadline_min",
                  "registered_day", "units_supplied", "status")


class Patient:
    """__slots__ = no per-object dictionary -> about 3x less memory than a dict."""
    __slots__ = PATIENT_FIELDS

    def __init__(self, **values):
        for f in PATIENT_FIELDS:
            setattr(self, f, values[f])

    def to_dict(self):
        return {f: getattr(self, f) for f in PATIENT_FIELDS}


class Database:
    def __init__(self):
        self.today = 0
        self.hospitals = {}
        self.roads = []
        self.patients = {}

    def add_hospital(self, hid, address, distance_km, min_safe):
        self.hospitals[hid] = {"address": address, "distance_km": distance_km,
                               "min_safe": min_safe, "stock": {}}

    def add_stock(self, hid, group, units, expiry_day):
        lots = self.hospitals[hid]["stock"].setdefault(group, {})
        lots[expiry_day] = lots.get(expiry_day, 0) + units

    def advance_day(self, days=1):
        """Move the calendar forward; expired batches are thrown away (wastage)."""
        self.today += days
        wasted = 0
        for h in self.hospitals.values():
            stock = h["stock"]
            for group in list(stock):
                lots = stock[group]
                for e in [e for e in lots if e <= self.today]:
                    wasted += lots.pop(e)
                if not lots:
                    del stock[group]
        return wasted

    # ---- file storage ---------------------------------------------------------
    def save(self, path=DATA_FILE):
        data = {"version": FILE_VERSION, "today": self.today,
                "hospitals": self.hospitals, "roads": self.roads,
                "patients": {pid: p.to_dict() for pid, p in self.patients.items()}}
        tmp = path + ".tmp"                 # write to a temp file first, then swap:
        with open(tmp, "w") as f:           # a crash can never leave a half-written file
            json.dump(data, f)
        os.replace(tmp, path)
        print(f"Data saved to {path}")

    def load(self, path=DATA_FILE):
        if not os.path.exists(path):
            return
        try:
            with open(path) as f:
                data = json.load(f)
            if data.get("version") != FILE_VERSION:
                raise ValueError("old file format")
            hospitals = data["hospitals"]
            for h in hospitals.values():    # JSON keys are text -> back to numbers
                h["stock"] = {g: {int(e): n for e, n in lots.items()}
                              for g, lots in h["stock"].items()}
            patients = {pid: Patient(**d) for pid, d in data["patients"].items()}
            self.today, self.hospitals = data["today"], hospitals
            self.roads, self.patients = data["roads"], patients
            print(f"Loaded day {self.today}: {len(self.hospitals)} hospital(s), "
                  f"{len(self.roads)} road(s), {len(self.patients)} patient(s).")
        except (ValueError, KeyError, TypeError, OSError) as err:
            os.replace(path, path + ".bak")
            print(f"Could not read {path} ({err}). Old file kept as {path}.bak, "
                  f"starting with empty data.")


# =============================================================== prompts
def read_hospital(db):
    hid = input("Hospital ID: ").strip()
    if not hid:
        print("ID cannot be empty.")
        return
    if hid in db.hospitals:
        print("This hospital ID already exists.")
        return
    address = input("Address: ").strip()
    distance = ask_number("Distance from collection point (km): ", float)
    min_safe = ask_number("Minimum safe stock to keep per blood group: ")
    db.add_hospital(hid, address, distance, min_safe)

    while True:
        group = ask_blood_group("Blood group available (e.g. O-, A+): ")
        units = ask_number(f"Units of {group}: ", minimum=1)
        days = ask_number("These units expire in how many days? ", minimum=1)
        db.add_stock(hid, group, units, db.today + days)
        if not ask_yes("Add another blood group / batch?"):
            break
    print(f"Hospital {hid} saved.")


def read_road(db):
    if len(db.hospitals) < 2:
        print("Add at least two hospitals first.")
        return
    a = ask_hospital(db, "First hospital ID: ")
    b = ask_hospital(db, "Second hospital ID: ")
    if a == b:
        print("A road needs two different hospitals.")
        return
    minutes = ask_number("Travel time between them (minutes): ", minimum=1)
    db.roads.append([a, b, minutes])
    print(f"Road {a} <-> {b} ({minutes} min) saved.")


def read_patient(db):
    if not db.hospitals:
        print("Add at least one hospital first.")
        return
    pid = input("Patient ID: ").strip()
    if not pid:
        print("ID cannot be empty.")
        return
    if pid in db.patients:
        print("This patient ID already exists.")
        return

    name = input("Patient name: ").strip()
    age = ask_number("Age: ", maximum=120)
    address = input("Patient home address: ").strip()
    group = ask_blood_group("Patient blood group: ")
    units = ask_number("Units of blood needed: ", minimum=1)
    print(URGENCY_MENU)
    urgency = ask_number("Choose 1, 2 or 3: ", minimum=1, maximum=3)
    print("Medical condition:")
    for k, (desc, _) in CONDITIONS.items():
        print(f"  {k} = {desc}")
    condition = ask_number("Choose condition: ", minimum=1, maximum=len(CONDITIONS))
    bleeding = ask_yes("Is the patient actively bleeding right now?")
    hb = ask_number("Haemoglobin level in g/dL (0 if unknown): ", float, maximum=25)
    hospital_id = ask_hospital(db, "Hospital where the blood is needed (ID): ")
    deadline = ask_number("Blood must arrive within how many minutes? ", minimum=1)

    p = Patient(name=name, age=age, address=address, blood_group=group,
                units_needed=units, urgency=urgency, condition=condition,
                bleeding=bleeding, hemoglobin=hb, hospital_id=hospital_id,
                deadline_min=deadline, registered_day=db.today,
                units_supplied=0, status="waiting")
    db.patients[pid] = p
    print(f"Patient {name} saved. Need score = {need_score(p, db.today)[0]}")

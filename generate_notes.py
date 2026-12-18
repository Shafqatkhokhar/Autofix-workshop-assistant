"""Generate fictional service notes for the AutoFix Workshop assistant.

All data is randomly generated sample data. No real customers, vehicles
or workshop records are used. Run with a fixed seed so results are repeatable.

Usage:
    python scripts/generate_notes.py            # 40 notes, seed 42
    python scripts/generate_notes.py --count 60 --seed 7
"""
import argparse
import json
import random
from datetime import date, timedelta
from pathlib import Path

OUT_FILE = Path(__file__).resolve().parent.parent / "data" / "service_notes.json"

LABOUR_RATE = 45.0  # fictional hourly rate, in dollars

# job type -> (labour hours range, [(part, min price, max price), ...], warranty note)
JOB_TYPES = {
    "Oil and filter change": (
        (0.5, 1.0),
        [("Engine oil 5W-30 (4L)", 28, 45), ("Oil filter", 6, 14)],
        "Parts 6 months; no warranty on fluid top-ups.",
    ),
    "Front brake pad replacement": (
        (1.0, 2.0),
        [("Front brake pads (set)", 35, 80), ("Brake cleaner", 5, 9)],
        "Pads 12 months or 12,000 km. Labour 3 months.",
    ),
    "Brake disc and pad replacement": (
        (1.5, 3.0),
        [("Brake discs (pair)", 70, 160), ("Brake pads (set)", 35, 80)],
        "Parts 12 months. Labour 6 months.",
    ),
    "Battery replacement": (
        (0.3, 0.8),
        [("12V battery", 75, 150)],
        "Battery 24 months, free replacement if faulty.",
    ),
    "Spark plug replacement": (
        (1.0, 2.0),
        [("Spark plugs (set of 4)", 20, 55), ("Ignition coil", 30, 70)],
        "Parts 12 months. Labour 3 months.",
    ),
    "Air conditioning regas": (
        (1.0, 1.5),
        [("R134a refrigerant", 25, 45), ("AC leak dye", 8, 12)],
        "No warranty if leak is found later in a component not replaced.",
    ),
    "Timing belt replacement": (
        (3.0, 5.5),
        [("Timing belt kit", 90, 220), ("Water pump", 45, 110), ("Coolant (5L)", 15, 25)],
        "Parts and labour 12 months or 20,000 km.",
    ),
    "Clutch replacement": (
        (5.0, 8.0),
        [("Clutch kit", 160, 380), ("Release bearing", 25, 60)],
        "Parts 12 months. Labour 6 months. Excludes driver misuse.",
    ),
    "Tyre replacement and balancing": (
        (0.8, 1.5),
        [("Tyre (each)", 55, 130), ("Valve stem", 2, 5)],
        "Tyre manufacturer warranty applies; fitting 30 days.",
    ),
    "Suspension strut replacement": (
        (2.0, 4.0),
        [("Front strut (each)", 70, 150), ("Strut mount kit", 25, 55)],
        "Parts 12 months. Labour 6 months.",
    ),
    "Wheel alignment": (
        (0.7, 1.2),
        [],
        "Alignment guaranteed for 30 days.",
    ),
    "Alternator replacement": (
        (1.5, 3.0),
        [("Alternator", 120, 300), ("Serpentine belt", 15, 35)],
        "Alternator 12 months. Labour 6 months.",
    ),
    "Coolant flush": (
        (0.8, 1.5),
        [("Coolant (5L)", 15, 25), ("Thermostat gasket", 4, 9)],
        "Fluids not covered; parts 3 months.",
    ),
    "General diagnostic check": (
        (0.5, 1.5),
        [],
        "No warranty; diagnostic fee is credited if repair is booked.",
    ),
}

MAKES = {
    "Toyota": ["Corolla", "Yaris", "Hilux"],
    "Honda": ["Civic", "City", "Jazz"],
    "Suzuki": ["Swift", "Alto", "Vitara"],
    "Hyundai": ["Elantra", "Tucson", "i10"],
    "Nissan": ["Sunny", "Micra", "Qashqai"],
}

FAULT_NOTES = [
    "Customer reported a squealing noise when braking.",
    "Warning light came on during a long drive.",
    "Vehicle was hard to start in the morning.",
    "Routine service due by mileage.",
    "Customer noticed a slight vibration at highway speed.",
    "Engine ran rough at idle.",
    "Car pulled to the left on a straight road.",
    "Cabin air was not getting cold.",
]

TECHNICIANS = ["Tech A", "Tech B", "Tech C", "Tech D"]


def make_note(i: int, rng: random.Random) -> dict:
    job = rng.choice(list(JOB_TYPES))
    hours_range, part_options, warranty = JOB_TYPES[job]
    make = rng.choice(list(MAKES))
    model = rng.choice(MAKES[make])

    labour_hours = round(rng.uniform(*hours_range) * 2) / 2  # nearest half hour
    labour_hours = max(labour_hours, 0.5)

    parts = []
    for name, lo, hi in part_options:
        qty = 2 if "pair" in name.lower() or "each" in name.lower() else 1
        unit = round(rng.uniform(lo, hi), 2)
        parts.append({"part": name, "qty": qty, "unit_price": unit})

    parts_total = sum(p["qty"] * p["unit_price"] for p in parts)
    labour_total = labour_hours * LABOUR_RATE
    total = round(parts_total + labour_total, 2)

    service_date = date(2026, 1, 1) + timedelta(days=rng.randint(0, 340))

    return {
        "note_id": f"SN-{i:04d}",
        "date": service_date.isoformat(),
        "vehicle": {
            "make": make,
            "model": model,
            "year": rng.randint(2008, 2024),
            "mileage_km": rng.randint(15_000, 220_000),
        },
        "job_type": job,
        "customer_complaint": rng.choice(FAULT_NOTES),
        "parts": parts,
        "labour_hours": labour_hours,
        "labour_rate": LABOUR_RATE,
        "total_price": total,
        "warranty_note": warranty,
        "technician": rng.choice(TECHNICIANS),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--count", type=int, default=40, help="number of notes (default 40)")
    parser.add_argument("--seed", type=int, default=42, help="random seed (default 42)")
    args = parser.parse_args()

    rng = random.Random(args.seed)
    notes = [make_note(i, rng) for i in range(1, args.count + 1)]

    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(json.dumps(notes, indent=2), encoding="utf-8")
    print(f"Wrote {len(notes)} generated sample notes to {OUT_FILE}")


if __name__ == "__main__":
    main()

"""Load the generated JSON notes into a local SQLite database."""
import json
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JSON_FILE = ROOT / "data" / "service_notes.json"
DB_FILE = ROOT / "data" / "service_notes.db"


def main() -> None:
    if not JSON_FILE.exists():
        raise SystemExit("data/service_notes.json not found. Run scripts/generate_notes.py first.")

    notes = json.loads(JSON_FILE.read_text(encoding="utf-8"))

    if DB_FILE.exists():
        DB_FILE.unlink()  # rebuild from scratch so the store always matches the JSON

    con = sqlite3.connect(DB_FILE)
    con.execute(
        """CREATE TABLE notes (
            note_id TEXT PRIMARY KEY,
            date TEXT,
            make TEXT,
            model TEXT,
            year INTEGER,
            mileage_km INTEGER,
            job_type TEXT,
            customer_complaint TEXT,
            parts TEXT,
            labour_hours REAL,
            total_price REAL,
            warranty_note TEXT,
            technician TEXT
        )"""
    )
    rows = [
        (
            n["note_id"], n["date"], n["vehicle"]["make"], n["vehicle"]["model"],
            n["vehicle"]["year"], n["vehicle"]["mileage_km"], n["job_type"],
            n["customer_complaint"],
            "; ".join(f'{p["qty"]} x {p["part"]} @ {p["unit_price"]:.2f}' for p in n["parts"]) or "none",
            n["labour_hours"], n["total_price"], n["warranty_note"], n["technician"],
        )
        for n in notes
    ]
    con.executemany("INSERT INTO notes VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)", rows)
    con.commit()
    con.close()
    print(f"Loaded {len(rows)} notes into {DB_FILE}")


if __name__ == "__main__":
    main()

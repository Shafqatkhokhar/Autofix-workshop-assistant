"""Small command line tool to read service notes back from the store.

    python app/cli.py list              # first 5 notes
    python app/cli.py list --limit 10
    python app/cli.py search brake      # search job type, complaint, parts, vehicle
    python app/cli.py show SN-0001      # full detail of one note
"""
import argparse
import sqlite3
from pathlib import Path

DB_FILE = Path(__file__).resolve().parent.parent / "data" / "service_notes.db"


def connect() -> sqlite3.Connection:
    if not DB_FILE.exists():
        raise SystemExit("Store not found. Run: python scripts/build_data.py")
    con = sqlite3.connect(DB_FILE)
    con.row_factory = sqlite3.Row
    return con


def print_row(r: sqlite3.Row) -> None:
    print(f'{r["note_id"]} | {r["date"]} | {r["year"]} {r["make"]} {r["model"]} | '
          f'{r["job_type"]} | {r["labour_hours"]}h | ${r["total_price"]:.2f}')


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    l = sub.add_parser("list"); l.add_argument("--limit", type=int, default=5)
    s = sub.add_parser("search"); s.add_argument("term")
    d = sub.add_parser("show"); d.add_argument("note_id")
    args = p.parse_args()

    con = connect()
    if args.cmd == "list":
        for r in con.execute("SELECT * FROM notes ORDER BY note_id LIMIT ?", (args.limit,)):
            print_row(r)
    elif args.cmd == "search":
        like = f"%{args.term}%"
        rows = con.execute(
            """SELECT * FROM notes WHERE job_type LIKE ? OR customer_complaint LIKE ?
               OR parts LIKE ? OR make LIKE ? OR model LIKE ? ORDER BY note_id""",
            (like, like, like, like, like),
        ).fetchall()
        for r in rows:
            print_row(r)
        print(f"{len(rows)} match(es) for '{args.term}'")
    else:
        r = con.execute("SELECT * FROM notes WHERE note_id = ?", (args.note_id,)).fetchone()
        if not r:
            raise SystemExit(f"No note {args.note_id}")
        for k in r.keys():
            print(f"{k:20}: {r[k]}")


if __name__ == "__main__":
    main()

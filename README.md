# AutoFix Workshop Assistant

Starter repository for the AutoFix Workshop assistant. This first stage generates
a set of fictional service notes and loads them into a small searchable store.

> **All data in this repository is generated sample data.** It is produced by a
> script with random values for a fictional workshop. It contains no real
> customers, real vehicles or real workshop records.

## Folder layout

```
data/      generated service notes (service_notes.json) and the SQLite store
scripts/   generate_notes.py, load_store.py, build_data.py
app/       cli.py - command line tool to read notes back
```

## Requirements

Python 3.9 or newer. No extra packages are needed (standard library only).

## Setup and regenerate the data (one command)

```bash
git clone <your-repo-url>
cd autofix-assistant
python scripts/build_data.py
```

This writes `data/service_notes.json` (40 notes by default) and builds
`data/service_notes.db` (SQLite). The random seed is fixed, so everyone gets
the same data. To change it, run the steps yourself:

```bash
python scripts/generate_notes.py --count 60 --seed 7
python scripts/load_store.py
```

## Read notes back from the store

```bash
python app/cli.py list              # first 5 notes
python app/cli.py list --limit 10
python app/cli.py search brake      # job type, complaint, parts, vehicle
python app/cli.py show SN-0001      # full detail of one note
```

Example output:

```
SN-0001 | 2026-... | 2016 Honda Civic | Oil and filter change | 1.0h | $...
```

## What the data is

Each note has: `note_id`, `date`, `vehicle` (make, model, year, mileage),
`job_type`, `customer_complaint`, `parts` (name, quantity, unit price),
`labour_hours`, `labour_rate` (fictional $45/h), `total_price`
(parts + labour), `warranty_note` and `technician`.

There are 14 job types (oil change, brakes, battery, timing belt, clutch,
alignment and more). Prices and hours are realistic ranges, not real quotes.

## Screen recording

(Optional) Link to a short recording of the commands above running: _add link here_

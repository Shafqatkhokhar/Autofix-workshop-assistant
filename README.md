# AutoFix Workshop Assistant

A starter project for the AutoFix Workshop assistant. This first stage generates
a set of fictional service notes and loads them into a small searchable store.

> **All data in this repository is generated sample data.** It is created by a
> script with random values for a fictional workshop. It contains no real
> customers, real vehicles or real workshop records.

## Folder layout

```
data/      generated service notes (service_notes.json) and the SQLite store
scripts/   generate_notes.py, load_store.py, build_data.py
app/       cli.py, a command line tool to read the notes back
```

## Requirements

Python 3.9 or newer. No extra packages are needed (standard library only).

## Setup and regenerate the data (one command)

```bash
git clone https://github.com/Shafqatkhokhar/Autofix-workshop-assistant.git
cd Autofix-workshop-assistant
python scripts/build_data.py
```

This writes `data/service_notes.json` (40 notes) and builds
`data/service_notes.db` (SQLite). The random seed is fixed, so everyone gets
the same data.

To choose your own number of notes or seed, run the steps separately:

```bash
python scripts/generate_notes.py --count 60 --seed 7
python scripts/load_store.py
```

## Read notes back from the store

```bash
python app/cli.py list              # first 5 notes
python app/cli.py list --limit 10   # first 10 notes
python app/cli.py search brake      # search job type, complaint, parts, vehicle
python app/cli.py show SN-0001      # full details of one note
```

Example output of `python app/cli.py list`:

```
SN-0001 | 2026-05-06 | 2015 Toyota Corolla | Wheel alignment | 1.0h | $45.00
SN-0002 | 2026-01-14 | 2014 Hyundai Elantra | Suspension strut replacement | 2.0h | $305.14
SN-0003 | 2026-08-05 | 2018 Nissan Micra | Clutch replacement | 7.5h | $552.13
SN-0004 | 2026-11-06 | 2016 Suzuki Swift | Coolant flush | 1.0h | $69.21
SN-0005 | 2026-04-09 | 2010 Toyota Hilux | Timing belt replacement | 3.5h | $450.39
```

## What the data is

Each note has: `note_id`, `date`, `vehicle` (make, model, year, mileage),
`job_type`, `customer_complaint`, `parts` (name, quantity, unit price),
`labour_hours`, `labour_rate` (a fictional $45 per hour), `total_price`
(parts plus labour), `warranty_note` and `technician`.

There are 14 job types, such as oil change, brake work, battery, timing belt,
clutch and wheel alignment. Prices and hours are realistic ranges, not real quotes.

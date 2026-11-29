"""Check the data dictionary against the p03 lookups, and validate listing files.

Usage:
    python scripts/check_dictionary.py                      # dictionary vs lookups
    python scripts/check_dictionary.py data/raw/x.csv ...   # also validate listing files
    python scripts/check_dictionary.py --selftest           # run on built-in synthetic rows

Standard library only. Exit code 1 if any error is found.
"""
import csv
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"


def read(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def load():
    fields = read(DATA / "data_dictionary.csv")
    areas = read(DATA / "area_lookup.csv")
    area_list = read(DATA / "areas.csv")
    blocks = read(DATA / "block_lookup.csv")
    return fields, areas, area_list, blocks


def enum_values(field):
    return [v.strip() for v in field["allowed_values"].split(";")]


def check_dictionary(fields, areas, area_list, blocks):
    errors = []
    by_name = {f["field"]: f for f in fields}
    sub_ids = set(enum_values(by_name["sub_area_id"]))
    lookup_ids = {a["sub_area_id"] for a in areas}
    list_ids = {a["area_id"] for a in area_list}
    if sub_ids != lookup_ids:
        errors.append(f"sub_area_id values differ from area_lookup: {sorted(sub_ids ^ lookup_ids)}")
    if sub_ids != list_ids:
        errors.append(f"sub_area_id values differ from areas.csv area_id: {sorted(sub_ids ^ list_ids)}")
    if not {"riffa_views", "riffa_rest"} <= sub_ids:
        errors.append("Riffa Views and Rest of Riffa must be separate sub_area_id values")
    for b in blocks:
        if not re.fullmatch(r"\d{4}", b["block"]):
            errors.append(f"block_lookup: block {b['block']!r} is not 4 digits")
        if b["sub_area_id"] not in sub_ids:
            errors.append(f"block_lookup: block {b['block']} has unknown sub_area_id {b['sub_area_id']}")
    if len({b["block"] for b in blocks}) != len(blocks):
        errors.append("block_lookup: duplicate block numbers")
    return errors


def is_number(v):
    try:
        return float(v) > 0
    except ValueError:
        return False


def is_int(v):
    return re.fullmatch(r"\d+", v) is not None


def is_date(v):
    try:
        date.fromisoformat(v)
        return True
    except ValueError:
        return False


def validate_rows(rows, columns, fields, blocks, label):
    errors, warnings = [], []
    collected = [f for f in fields if f["stage"] == "collected"]
    names = [f["field"] for f in collected]
    missing = [n for n in names if n not in columns]
    extra = [c for c in columns if c not in names]
    if missing:
        errors.append(f"{label}: missing columns {missing}")
    if extra:
        warnings.append(f"{label}: columns not in the dictionary {extra}")
    block_area = {b["block"]: b["sub_area_id"] for b in blocks}
    for i, row in enumerate(rows, start=2):
        where = f"{label} line {i}"
        purpose = row.get("purpose", "")
        for f in collected:
            n = f["field"]
            v = (row.get(n) or "").strip()
            applies = f["applies_to"] in ("both", purpose)
            req = f["required"].startswith("yes") and applies
            if not v:
                if req:
                    errors.append(f"{where}: {n} is required")
                continue
            if not applies:
                errors.append(f"{where}: {n} should be blank on {purpose} rows")
                continue
            t = f["type"]
            if t == "enum" and v not in enum_values(f):
                errors.append(f"{where}: {n} = {v!r} not in {enum_values(f)}")
            elif t == "number" and not is_number(v):
                errors.append(f"{where}: {n} = {v!r} is not a positive number")
            elif t == "integer" and not is_int(v):
                errors.append(f"{where}: {n} = {v!r} is not a whole number")
            elif t == "date" and not is_date(v):
                errors.append(f"{where}: {n} = {v!r} is not YYYY-MM-DD")
        blk = (row.get("block") or "").strip()
        if blk:
            if not re.fullmatch(r"\d{4}", blk):
                errors.append(f"{where}: block {blk!r} must be 4 digits with leading zero")
            elif blk not in block_area:
                warnings.append(f"{where}: block {blk} is not in block_lookup")
            elif block_area[blk] != row.get("sub_area_id"):
                errors.append(f"{where}: block {blk} belongs to {block_area[blk]}, row says {row.get('sub_area_id')}")
        if row.get("ewa_cap_bhd") and row.get("ewa_included") != "capped":
            errors.append(f"{where}: ewa_cap_bhd is set but ewa_included is not 'capped'")
    return errors, warnings


def selftest_rows(fields):
    """Synthetic rows (not real listings): two valid, one with a Riffa mix-up."""
    base = {f["field"]: "" for f in fields if f["stage"] == "collected"}
    common = dict(source="property_finder", url="https://example.com/x", collected_date="2026-12-10",
                  property_type="apartment", location_raw="example", furnishing="furnished",
                  size_sqm="120", bedrooms="2")
    good_rent = dict(base, **common, listing_id="T1", purpose="rent", sub_area_id="riffa_views",
                 block="0948", monthly_rent_bhd="450", rent_period_listed="monthly",
                 ewa_included="capped", ewa_cap_bhd="30")
    good_sale = dict(base, **common, listing_id="T2", purpose="sale", sub_area_id="juffair",
                 block="0324", price_bhd="85000")
    bad = dict(base, **common, listing_id="T3", purpose="rent", sub_area_id="riffa_rest",
           block="0948", monthly_rent_bhd="400", rent_period_listed="monthly", ewa_included="maybe",
           price_bhd="90000")
    return [good_rent, good_sale, bad], list(base)


def main(argv):
    fields, areas, area_list, blocks = load()
    errors = check_dictionary(fields, areas, area_list, blocks)
    print(f"Dictionary: {len(fields)} fields; {len(areas)} sub-areas; {len(blocks)} blocks")
    warnings = []
    if "--selftest" in argv:
        rows, cols = selftest_rows(fields)
        e, w = validate_rows(rows, cols, fields, blocks, "selftest")
        expected = [x for x in e if "line 4" in x]
        unexpected = [x for x in e if "line 4" not in x]
        print(f"Selftest: bad row raised {len(expected)} errors (expected 3); valid rows raised {len(unexpected)}")
        for x in expected:
            print("  caught:", x)
        if len(expected) != 3 or unexpected:
            errors += unexpected or ["selftest did not catch the bad row as expected"]
    for path in [a for a in argv if not a.startswith("--")]:
        with open(path, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            rows = list(reader)
            e, w = validate_rows(rows, reader.fieldnames or [], fields, blocks, path)
        errors += e
        warnings += w
    for w in warnings:
        print("WARNING:", w)
    for e in errors:
        print("ERROR:", e)
    print("OK" if not errors else f"{len(errors)} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

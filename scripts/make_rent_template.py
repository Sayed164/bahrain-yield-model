"""Build the rent collection template from data/data_dictionary.csv (p05).

Usage:
    python scripts/make_rent_template.py          # writes data/templates/rent_listings_template.csv
    python scripts/make_rent_template.py --check  # also validates it with check_dictionary.py

The columns are the dictionary's collected fields, in dictionary order, so the
template can never drift from the dictionary: change the dictionary, re-run this.
Standard library only.
"""
import csv
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DICT = ROOT / "data" / "data_dictionary.csv"
OUT = ROOT / "data" / "templates" / "rent_listings_template.csv"


def collected_fields():
    with open(DICT, newline="", encoding="utf-8") as f:
        return [r["field"] for r in csv.DictReader(f) if r["stage"] == "collected"]


def main(argv):
    cols = collected_fields()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow(cols)
    print(f"Wrote {OUT.relative_to(ROOT)} with {len(cols)} columns")
    if "--check" in argv:
        return subprocess.call([sys.executable, str(ROOT / "scripts" / "check_dictionary.py"), str(OUT)])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

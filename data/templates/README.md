# data/templates

`rent_listings_template.csv` is the header for rent collection files (p08, p09, p11). Its columns are the dictionary's collected fields, in dictionary order. Rebuild it with `python scripts/make_rent_template.py --check` whenever `data/data_dictionary.csv` changes.

Filling it in:
- `purpose` = rent; leave `price_bhd` blank.
- `sub_area_id` is one of the 11 values in `data/area_lookup.csv`. Riffa listings go under `riffa_views` or `riffa_rest`, never a plain `riffa`.
- Yearly rents: divide by 12 into `monthly_rent_bhd` and set `rent_period_listed` = yearly.
- Save filled copies to `data/raw/<type>_rent_<YYYY-MM-DD>.csv` (git-ignored) and validate them with `python scripts/check_dictionary.py <file>`.

Collection waits for Property Finder's written permission (`data/TERMS_DECISION.md`).

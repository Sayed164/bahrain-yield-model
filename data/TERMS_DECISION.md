# Terms-of-use decision: Property Finder Bahrain (p05, 30 Nov 2026)

Applies to Project 2 (this repo) and Project 1 (valuation report generator), which reuses the same listings dataset.
Project 1 had no earlier decision; this one replaces its "check the terms or collect a manual sample" note.

## What the terms say
Source: propertyfinder.bh Terms of Use (https://www.propertyfinder.com/bh/terms-and-conditions/, read 30 Nov 2026; no last-updated date shown; governed by the laws of the Kingdom of Bahrain, cl. 15.1).

- cl. 2.2.1: no automated means to access, retrieve, scrape or index the website.
- cl. 2.2.4: no constructing a searchable database of properties or building a database of property information.
- cl. 10.2: no copying or storing content beyond personal, non-commercial use; no modifying, distributing or re-posting anything from the website.
- cl. 4.3: no commercial or business use without written agreement.
- No exception for research or academic use.

robots.txt (checked 30 Nov 2026) disallows search and filtered query URLs; it does not override the terms.
This is a plain reading for a student project, not legal advice.

## Decision
1. **Ask first, collect nothing until permission is given.** Email Property Finder Bahrain asking for written permission to collect listings (scraping or manual) and build a dataset for a non-commercial student portfolio project. Collection tasks p06–p11 stay blocked until a written yes arrives. Keep the reply (or a summary of it) here.
2. **If permission is given:** follow any conditions they set (rate limits, scope, attribution). By default: collect slowly, at most once per quarter, only the fields in `data_dictionary.csv`, and credit Property Finder as the source.
3. **If permission is refused or there's no reply:** do not collect from Property Finder; revisit the data source (other sites' terms, RERA/SLRB published figures) before p06.

## What may go in the public repo
- Code, the data dictionary, area and block lookups, templates (headers only), notebooks without listing-level output.
- **Aggregates only:** medians, counts and percentiles by sub_area_id × property_type × bedrooms (flag cells with fewer than 15 listings); model coefficients, SHAP summaries, yields, charts, the dashboard and the market snapshot.
- **Never:** listing-level rows (raw or cleaned), URLs, listing_id, descriptions, agent names, photos, or anything copied from a listing page.

## data/raw and data/clean stay out of Git
`data/raw/*.csv` and `data/clean/*.csv` are git-ignored; only their README files are tracked. Dated snapshots live on Sayed's Mac and are backed up privately.

## Log
| Date | Event |
|---|---|
| 2026-11-30 | Terms reviewed; decision recorded; permission email drafted |

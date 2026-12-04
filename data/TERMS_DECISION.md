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

## Source review (p06 prep, 4 Dec 2026)
Done while waiting for Property Finder. Nothing was collected. Terms and robots.txt read on 4 Dec 2026; a plain reading for a student project, not legal advice.

### Listing sites
| Source | What it has | Coverage of the 11 sub-areas | Terms: collect / build a dataset / publish aggregates | robots.txt | Risk |
|---|---|---|---|---|---|
| **Property Finder** (propertyfinder.bh) | Largest portal: about 11,500 apartments for rent and 8,600 properties for sale; size, beds, baths, furnishing, amenities, agent | All 11, including Riffa Views as its own location | No / No / not covered (cl. 2.2.1, 2.2.4, 10.2) | Blocks search and filter URLs | Blocked until written permission (see Decision) |
| **dubizzle Bahrain** (dubizzle.com.bh, ex-OLX; Dubizzle Middle East FZ-LLC) | General classifieds with a property section (agents and owners); size and building often missing | Likely all 11 but thinner in Amwaj, Reef, Diyar and Riffa Views (not counted, the site blocked our fetch) | No / No / not covered. Terms s.8 ban bots and crawlers, bypassing robot exclusions, and compiling "a collection, compilation, database or directory" in single or multiple downloads, so manual copying into a dataset is also out. s.7: personal, domestic use only; commercial use needs a licence. No research exception | Allows ad pages; blocks filter= and API URLs | High without permission; could be OK with written permission |
| **mourjan** (mourjan.com; Mourjan Classifieds FZ-LLC, UAE) | Classifieds, mostly owners, text-only ads; size and beds often in free text | Mostly older, non-freehold areas (Hidd, Riffa, Janabiya, Busaiteen); few in Amwaj, Reef, Diyar | No / not covered / No. s.3 bans bots, spiders and scrapers without express written permission; s.4 bans copying or distributing content without written consent and claims compilation and database rights | Blocks /api/, /search/, /detail/ | High; messy data even with permission |
| **expat.com** (Expat Blog Limitée, Mauritius) | A few hundred Bahrain ads, many months old | Mostly Juffair, Seef and Manama | No bot clause, but reproduction needs prior written consent and use is "exclusively private" (Intellectual property sections); requests to contact@expat.com | Does not block /en/housing/ | Medium; too small to be the main source |

Property Finder bought Bahrain Property World in 2018, so there is no other large agent portal. Every site that has listings bans automated collection, and dubizzle and mourjan also ban building a dataset. None of them is a lower-risk substitute without permission.

### Official sources (aggregates only, no listings)
| Source | What it publishes | Terms | Use in this project |
|---|---|---|---|
| **SLRB** (slrb.gov.bh) | Live yearly totals and quarterly/half-year reports: number and value of transactions by governorate, top 10 districts, buyer nationality. No property type, no price per m², no rents | Terms of Use: excerpts may be reused for public benefit if SLRB is cited as the source; commercial use is banned; republishing on "personal websites" needs prior written consent. Datasets on data.gov.bh fall under the Bahrain Government Open Data License (free reuse with attribution) | Context in the market snapshot (market size, trend), with citations. Do not republish SLRB tables in the repo |
| **RERA / Aqari** (aqari.rera.gov.bh) | Quarterly market reports (public): transactions and value by area, top areas. Subscription dashboards with transaction counts and average sale price per sq ft by area, block and property type (Trowers, Jan 2024: free tier = overview dashboards; normal tier BHD 500/year adds the transactions dashboard). No rents | Not readable without logging in (JavaScript app); terms not checked | Best benchmark for sale prices (transactions, not asking prices) in p15. Paid tier only if Sayed approves the cost and its terms allow publishing aggregates |
| **Broker research** (CBRE, Knight Frank, Savills, ValuStrat) | Half-year reports with average apartment and villa rents and BHD/m² by area (e.g. Juffair, Seef, Amwaj, Reef) | Copyrighted; cite figures, don't copy tables | Cross-check for p15 yields and the snapshot |

No public source gives rents by area apart from listing sites and broker reports, so yields still need listings.

### Outcome
- Property Finder stays the first choice. No reply three weeks after the 30 Nov email (about 21 Dec) counts as a no.
- Recommended backup: **dubizzle Bahrain, only with written permission**. Ask now, in parallel, so a reply is not delayed until Property Finder answers. If yes: add `dubizzle` to the `source` enum in `data_dictionary.csv` before collecting, use the same template, and follow this file's public-repo rules.
- expat.com may be asked as a small top-up; mourjan is not worth it.
- RERA and SLRB figures are benchmarks and context only; they cannot replace listings.
- If no site gives permission, p06–p11 need re-planning in the tracker rather than collecting without permission.

## Log
| Date | Event |
|---|---|
| 2026-11-30 | Terms reviewed; decision recorded; permission email drafted |
| 2026-11-30 | Permission email sent to info@propertyfinder.bh |
| 2026-12-04 | No reply from Property Finder; p06–p11 still blocked. Other sources reviewed (see Source review); nothing collected |
| 2026-12-07 | Planned: follow-up email to info@propertyfinder.bh and phone call to +973 1619 1239 (replace with the outcome) |

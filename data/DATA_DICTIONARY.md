# Listings data dictionary

One dictionary for the shared Bahrain listings dataset used by Project 2 (this repo) and Project 1 (the valuation report generator). It starts from Project 1's field list (type, area/block, size, bedrooms, age, floor, view, parking, furnishing, asking price or rent, listing date) and adds the rent fields: `monthly_rent_bhd`, `ewa_included` and `furnishing` values, plus `rent_period_listed` and `ewa_cap_bhd`.

The machine-readable version is [`data_dictionary.csv`](data_dictionary.csv). Edit that file first, then regenerate this page. Check it with:

```bash
python scripts/check_dictionary.py --selftest          # dictionary vs the p03 lookups
python scripts/check_dictionary.py data/raw/<file>.csv  # validate a listings file
```

## How listings join to the area lookups

| Listing field | Joins to | Rule |
|---|---|---|
| `sub_area_id` | `area_lookup.csv` → `sub_area_id`, `areas.csv` → `area_id` | One of 11 values. Use it for every join and every group-by. |
| `block` | `block_lookup.csv` → `block` | 4-digit text with the leading zero (`0324`, not `324`). Blank if the listing doesn't show it. The block's `sub_area_id` must match the row's. |

- **Riffa stays split.** `riffa_views` and `riffa_rest` are separate `sub_area_id` values. In `area_lookup.csv` both have `area_id = riffa`, so never join or group listings on `area_id`.
- **Location fallback.** `lat`, `lon` and `freehold` come from `block_lookup` when the block is known, otherwise from `area_lookup`.
- Sale rows leave the rent fields blank. Rent rows leave `price_bhd` blank.

## Collected fields

| Field | Applies to | Type | Required | Allowed values / format | Unit | Joins to | Origin | Notes |
|---|---|---|---|---|---|---|---|---|
| `listing_id` | both | string | yes | site's own listing or reference number |  |  | p04 new | Unique within a source; first key for deduplication in p13 |
| `source` | both | enum | yes | property_finder |  |  | p04 new | Listing site; add new values here before collecting from another site |
| `url` | both | string | yes | full listing URL |  |  | p04 new | Link back to the listing for spot checks |
| `collected_date` | both | date | yes | YYYY-MM-DD |  |  | p04 new | Date the listing was collected; matches the date in the data/raw file name |
| `listing_date` | both | date | no | YYYY-MM-DD |  |  | Project 1 + 2 | Date the listing was posted or last updated; Project 1 uses it for the 12-month comparables window |
| `purpose` | both | enum | yes | sale; rent |  |  | Project 1 + 2 | Sale listing or rent listing |
| `property_type` | both | enum | yes | apartment; villa |  |  | Project 1 + 2 | Land and commercial are out of scope for both projects |
| `location_raw` | both | string | yes | location text exactly as shown on the site |  |  | p04 new | Kept so the sub_area_id and block mapping can be checked in p13 |
| `sub_area_id` | both | enum | yes | juffair; seef; amwaj; bahrain_bay_reef; diyar; busaiteen; saar; janabiya; hamala; riffa_views; riffa_rest |  | `area_lookup.sub_area_id; areas.csv area_id` | Project 1 + 2 | Area key for every join and every group-by; riffa_views and riffa_rest stay separate (never join or group on area_id) |
| `block` | both | string | no | 4-digit zero-padded block number e.g. 0324;  blank if not shown |  | `block_lookup.block` | Project 1 | Bahrain block (= postcode); store as text so the leading zero survives |
| `building_name` | both | string | no | tower or compound name as shown |  |  | p04 new | Used for multi-agent dedupe (p13) and grouped cross-validation (p19) |
| `price_bhd` | sale | number | yes (sale) | > 0 | BHD |  | Project 1 + 2 | Asking price (not a transaction price); blank on rent rows |
| `monthly_rent_bhd` | rent | number | yes (rent) | > 0 | BHD per month |  | p04 new (rent) | Asking rent per month; if the site shows a yearly rent divide by 12 and set rent_period_listed = yearly; blank on sale rows |
| `rent_period_listed` | rent | enum | yes (rent) | monthly; yearly |  |  | p04 new (rent) | Period the rent was shown in before conversion to monthly |
| `ewa_included` | rent | enum | yes (rent) | yes; no; capped; unknown |  |  | p04 new (rent) | Whether Electricity & Water Authority bills are in the rent; capped = included up to a monthly limit; unknown = not stated (p14 parses descriptions) |
| `ewa_cap_bhd` | rent | number | no | > 0;  only when ewa_included = capped | BHD per month |  | p04 new (rent) | Monthly EWA limit included in the rent |
| `furnishing` | both | enum | yes | furnished; semi_furnished; unfurnished; unknown |  |  | Project 1 + 2 (values fixed in p04) | Furnishing status as shown on the site; drives rent comparisons and Project 1's furnishing adjustment |
| `size_sqm` | both | number | yes | > 0 | m² |  | Project 1 + 2 | Built-up area; convert sq ft with × 0.092903 |
| `bedrooms` | both | integer | yes | 0 or more;  0 = studio |  |  | Project 1 + 2 | Number of bedrooms |
| `bathrooms` | both | integer | no | 0 or more |  |  | Project 2 | Number of bathrooms |
| `year_built` | both | integer | no | YYYY |  |  | Project 1 + 2 (age) | Completion year if shown; age is derived from it |
| `floor` | both | integer | no | 0 = ground;  apartments only |  |  | Project 1 | Floor level; Project 1 floor adjustment |
| `parking_spaces` | both | integer | no | 0 or more |  |  | Project 1 | Parking spaces included |
| `amenities_raw` | both | string | no | semicolon-separated list as shown |  |  | Project 1 + 2 | Parsed into feature flags in p14 (sea view; pool; gym; maid's room; parking) |
| `agent_name` | both | string | no | agency or agent name |  |  | p04 new | Helps spot the same unit posted by several agents in p13 |
| `description` | both | string | no | free text |  |  | p04 new | Source for EWA and furnishing when not in a structured field; stays out of the public repo until the p05 terms check |

## Derived in cleaning (p13–p14)

| Field | Applies to | Type | Required | Allowed values / format | Unit | Joins to | Origin | Notes |
|---|---|---|---|---|---|---|---|---|
| `area_id` | both | string |  | from area_lookup via sub_area_id |  | `area_lookup.area_id` | p03 | Parent area; both Riffa sub-areas share area_id = riffa so use it for labels only |
| `lat` | both | number |  | block_lookup centroid if block is known else area_lookup point | degrees | `block_lookup / area_lookup` | p03 | Map position |
| `lon` | both | number |  | block_lookup centroid if block is known else area_lookup point | degrees | `block_lookup / area_lookup` | p03 | Map position |
| `freehold` | both | enum |  | yes; partial; no |  | `block_lookup.freehold / area_lookup.freehold` | p03 | Block flag if block is known else the sub-area flag; partial zones are mixed-use apartment buildings only |
| `price_per_sqm_bhd` | sale | number |  | price_bhd / size_sqm | BHD per m² |  | Project 1 + 2 | Main price measure (p13) |
| `rent_per_sqm_bhd` | rent | number |  | monthly_rent_bhd / size_sqm | BHD per m² per month |  | p04 new (rent) | Rent measure for EDA (p15) |
| `age_years` | both | integer |  | collected year - year_built | years |  | Project 1 | Age at collection |

Feature flags (sea view, pool, gym, maid's room, parking) are parsed from `amenities_raw` and `description` in p14 and will be added here then.

## Caveats

- Prices and rents are **asking** figures, not transactions.
- No scraped data, including `description`, goes into `data/raw` in this public repo until the terms-of-use check in p05.

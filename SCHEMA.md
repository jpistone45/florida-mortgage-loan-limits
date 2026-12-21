# Schema and citation guide

## Files

| File | Contents |
|---|---|
| `data/florida-loan-limits.csv` | 134 rows: one row per Florida county per effective year (67 counties x calendar years 2026 and 2027). |
| `data/florida-loan-limits.json` | The same data grouped by county, with metadata, effective-date notes, national figures, and official source URLs. |
| `sources/` | Unmodified copies of the official HUD and FHFA files used to build the dataset. |
| `scripts/build_dataset.py` | Rebuilds the CSV and JSON from `sources/` and checks that all 67 counties are present with no duplicates, and that HUD's GSE limits file matches FHFA's county list. |
| `scripts/validate.py` | Independent validation of the published CSV and JSON. |

## `data/florida-loan-limits.csv` columns

| Column | Type | Definition |
|---|---|---|
| `fips` | string (5) | State + county FIPS code, e.g. `12081` for Manatee County. |
| `state_fips` | string (2) | State FIPS code. Always `12` (Florida). |
| `county_fips` | string (3) | County FIPS code within Florida, e.g. `081`. |
| `county_name` | string | County name, e.g. `Manatee County`. |
| `cbsa_code` | string (5) | Core Based Statistical Area code from FHFA. `99999` means the county is not in a metropolitan or micropolitan area. |
| `area_name` | string | HUD's name for the limit area (metropolitan area name, or `NON-METRO`). |
| `effective_year` | integer | Calendar year the limits apply to: `2026` or `2027`. See "Effective periods" below. |
| `fha_limit_1_unit` | integer | HUD FHA forward mortgage limit, one-unit property, in dollars. |
| `fha_limit_2_unit` | integer | HUD FHA forward mortgage limit, two-unit property. |
| `fha_limit_3_unit` | integer | HUD FHA forward mortgage limit, three-unit property. |
| `fha_limit_4_unit` | integer | HUD FHA forward mortgage limit, four-unit property. |
| `fha_limit_type` | string (1) | HUD's limit-type flag from the FHA forward limits file: `S` = standard area (at the national FHA floor), `H` = area with a limit above the national FHA floor. |
| `fha_high_cost` | boolean | `true` when `fha_limit_type` is `H`. |
| `fhfa_conforming_limit_1_unit` | integer | FHFA conforming loan limit, one-unit property. |
| `fhfa_conforming_limit_2_unit` | integer | FHFA conforming loan limit, two-unit property. |
| `fhfa_conforming_limit_3_unit` | integer | FHFA conforming loan limit, three-unit property. |
| `fhfa_conforming_limit_4_unit` | integer | FHFA conforming loan limit, four-unit property. |
| `fhfa_high_cost` | boolean | `true` when the county's one-unit conforming limit is above the FHFA baseline conforming loan limit for that year ($832,750 in 2026; $855,400 in 2027). |
| `high_cost_flag` | boolean | `true` when either `fha_high_cost` or `fhfa_high_cost` is `true`. |

All dollar amounts are whole dollars with no currency symbols or thousands separators. Booleans are lowercase `true` / `false`.

## `data/florida-loan-limits.json` structure

- `metadata`: title, description, geography, years, retrieval date, effective-date notes, national floor and baseline figures, official source URLs, license, and disclaimer.
- `counties`: array of 67 objects, sorted by FIPS code. Each object has `fips`, `state_fips`, `county_fips`, `county_name`, `cbsa_code`, `area_name_by_year`, and one object per year (`"2026"`, `"2027"`). Each year object contains `fha` (limits for 1-4 units, `limit_type`, `high_cost`), `fhfa_conforming` (limits for 1-4 units, `high_cost`), and `high_cost_flag`.

## Effective periods

- **FHA:** HUD publishes FHA forward limits by calendar year. The 2026 limits apply to FHA case numbers assigned on or after January 1, 2026, and the 2027 limits apply to FHA case numbers assigned on or after January 1, 2027.
- **FHFA conforming:** FHFA publishes conforming loan limits for mortgages acquired by Fannie Mae and Freddie Mac in the calendar year. The 2026 limits apply to loans acquired in 2026, and the 2027 limits apply to loans acquired in 2027.

## Official sources

| Data | Year | Source |
|---|---|---|
| FHA forward limits | 2026 | https://apps.hud.gov/pub/chums/cy2026-forward-limits.txt |
| FHA forward limits | 2027 | https://apps.hud.gov/pub/chums/cy2027-forward-limits.txt |
| Conforming limits (FHFA) | 2026 | https://www.fhfa.gov/document/d/cll/fullcountyloanlimitlist2026_hera-based_final_flat.csv |
| Conforming limits (FHFA) | 2027 | https://www.fhfa.gov/document/d/cll/fullcountyloanlimitlist2027_hera-based_final_flat.csv |
| Conforming limits cross-check (HUD GSE file) | 2026 | https://apps.hud.gov/pub/chums/cy2026-gse-limits.txt |
| Conforming limits cross-check (HUD GSE file) | 2027 | https://apps.hud.gov/pub/chums/cy2027-gse-limits.txt |
| HUD file layouts | | https://apps.hud.gov/pub/chums/file_layouts.html |
| FHFA conforming loan limit page | | https://www.fhfa.gov/data/conforming-loan-limit |
| FHA Mortgage Limits lookup | | https://entp.hud.gov/idapp/html/hicostlook.cfm |

All source files were retrieved on December 20, 2026.

## How to cite

Suggested citation:

> Florida FHA and FHFA Conforming Loan Limits by County, CY2026 and CY2027. Compiled from U.S. Department of Housing and Urban Development, FHA forward limits files (CY2026, CY2027), and Federal Housing Finance Agency, full county loan limit lists (2026, 2027). Retrieved December 20, 2026. https://github.com/jpistone45/florida-mortgage-loan-limits

When citing a figure, name the agency, the year, the county, and the unit count, for example: "HUD, CY2027 FHA forward limits, Monroe County, one-unit: $1,035,000."

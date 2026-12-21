# Florida Mortgage Loan Limits by County (FHA and FHFA Conforming), 2026 and 2027

Official HUD FHA forward mortgage limits and FHFA conforming loan limits for one-, two-, three-, and four-unit properties in all 67 Florida counties, for calendar years 2026 and 2027, in machine-readable CSV and JSON.

Every figure was taken directly from the official HUD and FHFA files listed under [Official sources](#official-sources). The conforming limits published by FHFA were cross-checked against HUD's own GSE limits files, and the two match for every Florida county in both years.

## Files

| File | Description |
|---|---|
| [`data/florida-loan-limits.csv`](data/florida-loan-limits.csv) | 134 rows (67 counties x 2026 and 2027) with FIPS codes, county names, FHA limits for 1-4 units, FHFA conforming limits for 1-4 units, high-cost flags, and effective year. |
| [`data/florida-loan-limits.json`](data/florida-loan-limits.json) | The same data grouped by county, with metadata, effective-date notes, national figures, and official source URLs. |
| [`SCHEMA.md`](SCHEMA.md) | Column definitions, JSON structure, effective periods, and citation guide. |
| [`sources/`](sources/) | Unmodified copies of the official HUD and FHFA source files (retrieved December 20, 2026). |
| [`scripts/build_dataset.py`](scripts/build_dataset.py) | Rebuilds the CSV and JSON from `sources/`. |
| [`scripts/validate.py`](scripts/validate.py) | Checks that all 67 counties are present for both years, with no duplicates or missing values, and that the JSON matches the CSV. |

## How Florida FHA loan limits work

FHA loan limits are the maximum mortgage amounts that FHA will insure, and they are set by county (or metropolitan area) and by number of units. Under the National Housing Act, an area's one-unit FHA limit is generally 115% of the area median home price, but not less than a national floor and not more than a national ceiling. The floor is 65% of the baseline conforming loan limit, and the ceiling is 150% of it.

- **2026:** the one-unit national floor was $541,287 (65% of the $832,750 baseline conforming limit). 51 Florida counties were at the floor.
- **2027:** the one-unit national floor is $556,010 (65% of the $855,400 baseline conforming limit). 53 Florida counties are at the floor; Sarasota and Manatee moved to the floor for 2027.
- In 2026, 16 Florida counties had a one-unit FHA limit above the floor. In 2027, 14 do: Baker, Broward, Clay, Collier, Duval, Martin, Miami-Dade, Monroe, Nassau, Okaloosa, Palm Beach, St. Johns, St. Lucie, and Walton.
- Monroe County has the highest one-unit FHA limit in Florida in both years: $990,150 in 2026 and $1,035,000 in 2027.
- The FHA limits apply based on the year the FHA case number is assigned.

## How FHFA conforming loan limits work

The conforming loan limit (CLL) is the maximum loan amount that Fannie Mae and Freddie Mac will acquire. FHFA sets it each year under the Housing and Economic Recovery Act of 2008 (HERA). In most of the United States, including most Florida counties, the limit is the baseline. In high-cost areas, where 115% of the local median home value exceeds the baseline, the limit is higher, up to a ceiling of 150% of the baseline.

- **2026:** the baseline one-unit conforming limit was $832,750.
- **2027:** the baseline one-unit conforming limit is $855,400, announced by FHFA on November 24, 2026.
- Monroe County is the only Florida county with a conforming limit above the baseline in either year: $990,150 (one-unit) in 2026 and $1,035,000 in 2027. The other 66 counties are at the baseline.
- A conventional loan above the conforming limit for its county and unit count is generally called a jumbo loan.

Two- to four-unit limits are higher than one-unit limits and are published in the same official files; all four unit counts are included in the dataset.

## One-unit limits by county

The table below shows one-unit limits only. Two-, three-, and four-unit limits are in the data files.

| FIPS | County | FHA 1-unit 2026 | FHA 1-unit 2027 | Conforming 1-unit 2026 | Conforming 1-unit 2027 |
|---|---|---:|---:|---:|---:|
| 12001 | Alachua County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12003 | Baker County | $580,750 | $580,750 | $832,750 | $855,400 |
| 12005 | Bay County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12007 | Bradford County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12009 | Brevard County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12011 | Broward County | $667,000 | $672,750 | $832,750 | $855,400 |
| 12013 | Calhoun County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12015 | Charlotte County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12017 | Citrus County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12019 | Clay County | $580,750 | $580,750 | $832,750 | $855,400 |
| 12021 | Collier County | $764,750 | $770,500 | $832,750 | $855,400 |
| 12023 | Columbia County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12027 | DeSoto County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12029 | Dixie County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12031 | Duval County | $580,750 | $580,750 | $832,750 | $855,400 |
| 12033 | Escambia County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12035 | Flagler County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12037 | Franklin County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12039 | Gadsden County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12041 | Gilchrist County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12043 | Glades County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12045 | Gulf County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12047 | Hamilton County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12049 | Hardee County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12051 | Hendry County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12053 | Hernando County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12055 | Highlands County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12057 | Hillsborough County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12059 | Holmes County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12061 | Indian River County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12063 | Jackson County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12065 | Jefferson County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12067 | Lafayette County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12069 | Lake County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12071 | Lee County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12073 | Leon County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12075 | Levy County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12077 | Liberty County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12079 | Madison County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12081 | Manatee County | $547,400 | $556,010 | $832,750 | $855,400 |
| 12083 | Marion County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12085 | Martin County | $603,750 | $603,750 | $832,750 | $855,400 |
| 12086 | Miami-Dade County | $667,000 | $672,750 | $832,750 | $855,400 |
| 12087 | Monroe County | $990,150 | $1,035,000 | $990,150 | $1,035,000 |
| 12089 | Nassau County | $580,750 | $580,750 | $832,750 | $855,400 |
| 12091 | Okaloosa County | $603,750 | $661,250 | $832,750 | $855,400 |
| 12093 | Okeechobee County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12095 | Orange County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12097 | Osceola County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12099 | Palm Beach County | $667,000 | $672,750 | $832,750 | $855,400 |
| 12101 | Pasco County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12103 | Pinellas County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12105 | Polk County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12107 | Putnam County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12109 | St. Johns County | $580,750 | $580,750 | $832,750 | $855,400 |
| 12111 | St. Lucie County | $603,750 | $603,750 | $832,750 | $855,400 |
| 12113 | Santa Rosa County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12115 | Sarasota County | $547,400 | $556,010 | $832,750 | $855,400 |
| 12117 | Seminole County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12119 | Sumter County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12121 | Suwannee County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12123 | Taylor County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12125 | Union County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12127 | Volusia County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12129 | Wakulla County | $541,287 | $556,010 | $832,750 | $855,400 |
| 12131 | Walton County | $603,750 | $661,250 | $832,750 | $855,400 |
| 12133 | Washington County | $541,287 | $556,010 | $832,750 | $855,400 |

## Using the data

Python:

```python
import csv
with open("data/florida-loan-limits.csv", newline="") as f:
    for row in csv.DictReader(f):
        if row["county_name"] == "Sarasota County" and row["effective_year"] == "2027":
            print(row["fha_limit_1_unit"], row["fhfa_conforming_limit_1_unit"])
```

```python
import json
data = json.load(open("data/florida-loan-limits.json"))
for county in data["counties"]:
    print(county["county_name"], county["2027"]["fha"]["1_unit"])
```

Command line (CSV):

```bash
# 2027 rows for Hillsborough County
grep '^12057' data/florida-loan-limits.csv
```

Rebuild and validate:

```bash
python3 scripts/build_dataset.py
python3 scripts/validate.py
```

See [SCHEMA.md](SCHEMA.md) for column definitions and a suggested citation.

## Official sources

| Data | Year | Source |
|---|---|---|
| HUD FHA forward limits | 2026 | https://apps.hud.gov/pub/chums/cy2026-forward-limits.txt |
| HUD FHA forward limits | 2027 | https://apps.hud.gov/pub/chums/cy2027-forward-limits.txt |
| FHFA conforming loan limits by county | 2026 | https://www.fhfa.gov/document/d/cll/fullcountyloanlimitlist2026_hera-based_final_flat.csv |
| FHFA conforming loan limits by county | 2027 | https://www.fhfa.gov/document/d/cll/fullcountyloanlimitlist2027_hera-based_final_flat.csv |
| HUD GSE (conforming) limits, used as a cross-check | 2026 | https://apps.hud.gov/pub/chums/cy2026-gse-limits.txt |
| HUD GSE (conforming) limits, used as a cross-check | 2027 | https://apps.hud.gov/pub/chums/cy2027-gse-limits.txt |
| HUD CHUMS file layouts | | https://apps.hud.gov/pub/chums/file_layouts.html |
| FHFA conforming loan limit data page | | https://www.fhfa.gov/data/conforming-loan-limit |
| FHFA announcement of the 2027 conforming loan limit | | https://www.fhfa.gov/news/news-release/fhfa-announces-conforming-loan-limit-for-2027 |
| HUD FHA Mortgage Limits lookup | | https://entp.hud.gov/idapp/html/hicostlook.cfm |

Source files were retrieved on December 20, 2026. Limits can be revised by the agencies, so confirm current figures with the official sources.

## Related educational Florida mortgage guides

- [2026 FHA loan limits by Florida county](https://floridafhaloan.com/blog/fha-loan-limits-florida-county-2026) and [2027 FHA loan limits by Florida county](https://floridafhaloan.com/blog/fha-loan-limits-florida-county-2027) on floridafhaloan.com
- [2026 Florida conforming loan limits by county](https://floridaconvloan.com/blog/2026-florida-conforming-loan-limits-by-county/) on floridaconvloan.com
- [VA loan limits in Florida](https://vafloridaloan.com/blog/va-loan-limits-florida-2026) on vafloridaloan.com
- [Florida DSCR loan guides](https://dscrfloridaloan.com/) on dscrfloridaloan.com
- [FHA loan limits in Sarasota](https://sarasotafhaloan.com/blog/fha-loan-limits-sarasota-2026) on sarasotafhaloan.com

## License

The underlying figures are works of the U.S. government. This compilation is released under [CC0 1.0 Universal](LICENSE).

## Disclosures

Compiled by Joe Pistone, CrossCountry Mortgage, NMLS 2087918. Licensed in Florida, Georgia, South Carolina, Tennessee, and Texas.

Contact: 941-260-3051 · joe.pistone@ccm.com

Equal Housing Opportunity. Educational only; not a commitment to lend.

Not affiliated with or endorsed by the U.S. Department of Housing and Urban Development (HUD), the Federal Housing Administration (FHA), the Federal Housing Finance Agency (FHFA), Fannie Mae, Freddie Mac, the U.S. Department of Veterans Affairs (VA), or any government agency.

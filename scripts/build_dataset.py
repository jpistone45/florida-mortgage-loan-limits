#!/usr/bin/env python3
"""Build data/florida-loan-limits.csv and .json from the official source files in sources/.

Sources (downloaded 2026-12-20):
  HUD CY2026 / CY2027 FHA forward limits:  https://apps.hud.gov/pub/chums/cy2026-forward-limits.txt , cy2027-forward-limits.txt
  HUD CY2026 / CY2027 GSE (conforming) limits: https://apps.hud.gov/pub/chums/cy2026-gse-limits.txt , cy2027-gse-limits.txt (cross-check only)
  FHFA full county loan limit lists 2026 / 2027: https://www.fhfa.gov/document/d/cll/fullcountyloanlimitlist{2026,2027}_hera-based_final_flat.csv
"""
import csv, json, os

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(HERE, "sources")
OUT = os.path.join(HERE, "data")
YEARS = (2026, 2027)

# County display names (FHFA/HUD publish names in uppercase; HUD truncates some at 15 characters).
NAMES = {
 "001": "Alachua", "003": "Baker", "005": "Bay", "007": "Bradford", "009": "Brevard", "011": "Broward",
 "013": "Calhoun", "015": "Charlotte", "017": "Citrus", "019": "Clay", "021": "Collier", "023": "Columbia",
 "027": "DeSoto", "029": "Dixie", "031": "Duval", "033": "Escambia", "035": "Flagler", "037": "Franklin",
 "039": "Gadsden", "041": "Gilchrist", "043": "Glades", "045": "Gulf", "047": "Hamilton", "049": "Hardee",
 "051": "Hendry", "053": "Hernando", "055": "Highlands", "057": "Hillsborough", "059": "Holmes",
 "061": "Indian River", "063": "Jackson", "065": "Jefferson", "067": "Lafayette", "069": "Lake", "071": "Lee",
 "073": "Leon", "075": "Levy", "077": "Liberty", "079": "Madison", "081": "Manatee", "083": "Marion",
 "085": "Martin", "086": "Miami-Dade", "087": "Monroe", "089": "Nassau", "091": "Okaloosa", "093": "Okeechobee",
 "095": "Orange", "097": "Osceola", "099": "Palm Beach", "101": "Pasco", "103": "Pinellas", "105": "Polk",
 "107": "Putnam", "109": "St. Johns", "111": "St. Lucie", "113": "Santa Rosa", "115": "Sarasota", "117": "Seminole",
 "119": "Sumter", "121": "Suwannee", "123": "Taylor", "125": "Union", "127": "Volusia", "129": "Wakulla",
 "131": "Walton", "133": "Washington",
}

def read_hud(fn):
    """Fixed-width HUD CHUMS limits file. Positions are 1-based in HUD's layout."""
    out = {}
    with open(os.path.join(SRC, fn), encoding="latin1") as f:
        for line in f:
            if line[106:130].strip() != "FLORIDA":
                continue
            cty = line[103:106]
            rec = {
                "cbsa_code": line[0:5],
                "area_name": line[10:60].strip(),
                "limit_type": line[65],  # S = standard (floor) area, H = high-cost / above-floor area
                "median_price": int(line[66:73]),
                "limits": [int(line[73 + 7 * i:80 + 7 * i]) for i in range(4)],
                "name": line[131:154].strip(),
                "effective": line[154:162].strip(),
            }
            assert cty not in out, f"duplicate {cty} in {fn}"
            out[cty] = rec
    return out

def read_fhfa(fn):
    out = {}
    with open(os.path.join(SRC, fn), encoding="latin1", newline="") as f:
        for row in csv.reader(f):
            if len(row) < 9 or row[3].strip() != "FL":
                continue
            cty = row[1].strip()
            assert cty not in out, f"duplicate {cty} in {fn}"
            out[cty] = {
                "name": row[2].strip(),
                "cbsa_code": row[4].strip(),
                "limits": [int(v.replace("$", "").replace(",", "").strip()) for v in row[5:9]],
            }
    return out

def main():
    rows = []
    national = {}
    for y in YEARS:
        fha = read_hud(f"cy{y}-forward-limits.txt")
        gse = read_hud(f"cy{y}-gse-limits.txt")
        fhfa = read_fhfa(f"fullcountyloanlimitlist{y}_hera-based_final_flat.csv")
        assert len(NAMES) == 67
        assert set(fha) == set(gse) == set(fhfa) == set(NAMES), (y, set(NAMES) ^ set(fha), set(NAMES) ^ set(fhfa))
        base = min(v["limits"][0] for v in fhfa.values())
        floor = min(v["limits"][0] for v in fha.values())
        national[y] = {"fhfa_baseline_one_unit": base, "fha_floor_one_unit": floor}
        for cty in sorted(NAMES):
            f, g, h = fha[cty], gse[cty], fhfa[cty]
            # cross-check: HUD's GSE limits file must equal FHFA's published county list
            assert g["limits"] == h["limits"], (y, cty, g["limits"], h["limits"])
            assert h["name"].replace(" COUNTY", "").startswith(f["name"].replace(" COUNTY", "").replace(" COUN", "").replace(" CO", "").strip()[:6]), (cty, h["name"], f["name"])
            assert f["limit_type"] in "SH"
            fhfa_hc = h["limits"][0] > base
            fha_hc = f["limit_type"] == "H"
            rows.append({
                "fips": "12" + cty,
                "state_fips": "12",
                "county_fips": cty,
                "county_name": NAMES[cty] + " County",
                "cbsa_code": h["cbsa_code"],
                "area_name": f["area_name"],
                "effective_year": y,
                "fha_limit_1_unit": f["limits"][0],
                "fha_limit_2_unit": f["limits"][1],
                "fha_limit_3_unit": f["limits"][2],
                "fha_limit_4_unit": f["limits"][3],
                "fha_limit_type": f["limit_type"],
                "fha_high_cost": str(fha_hc).lower(),
                "fhfa_conforming_limit_1_unit": h["limits"][0],
                "fhfa_conforming_limit_2_unit": h["limits"][1],
                "fhfa_conforming_limit_3_unit": h["limits"][2],
                "fhfa_conforming_limit_4_unit": h["limits"][3],
                "fhfa_high_cost": str(fhfa_hc).lower(),
                "high_cost_flag": str(fha_hc or fhfa_hc).lower(),
            })
    os.makedirs(OUT, exist_ok=True)
    cols = list(rows[0].keys())
    with open(os.path.join(OUT, "florida-loan-limits.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)

    counties = []
    for cty in sorted(NAMES):
        entry = {"fips": "12" + cty, "state_fips": "12", "county_fips": cty,
                 "county_name": NAMES[cty] + " County"}
        for y in YEARS:
            r = next(r for r in rows if r["county_fips"] == cty and r["effective_year"] == y)
            entry["cbsa_code"] = r["cbsa_code"]
            entry.setdefault("area_name_by_year", {})[str(y)] = r["area_name"]
            entry[str(y)] = {
                "fha": {
                    "1_unit": r["fha_limit_1_unit"], "2_unit": r["fha_limit_2_unit"],
                    "3_unit": r["fha_limit_3_unit"], "4_unit": r["fha_limit_4_unit"],
                    "limit_type": r["fha_limit_type"], "high_cost": r["fha_high_cost"] == "true",
                },
                "fhfa_conforming": {
                    "1_unit": r["fhfa_conforming_limit_1_unit"], "2_unit": r["fhfa_conforming_limit_2_unit"],
                    "3_unit": r["fhfa_conforming_limit_3_unit"], "4_unit": r["fhfa_conforming_limit_4_unit"],
                    "high_cost": r["fhfa_high_cost"] == "true",
                },
                "high_cost_flag": r["high_cost_flag"] == "true",
            }
        counties.append(entry)

    doc = {
        "metadata": {
            "title": "Florida FHA and FHFA Conforming Loan Limits by County, CY2026 and CY2027",
            "description": "Official HUD FHA forward mortgage limits and FHFA conforming loan limits for one- to four-unit properties in all 67 Florida counties, calendar years 2026 and 2027.",
            "geography": "Florida (state FIPS 12), 67 counties",
            "years": list(YEARS),
            "currency": "USD",
            "retrieved": "2026-12-20",
            "effective_dates": {
                "2026": {"fha": "FHA case numbers assigned on or after 2026-01-01", "fhfa_conforming": "Loans acquired by Fannie Mae or Freddie Mac in calendar year 2026"},
                "2027": {"fha": "FHA case numbers assigned on or after 2027-01-01", "fhfa_conforming": "Loans acquired by Fannie Mae or Freddie Mac in calendar year 2027"},
            },
            "national_figures": {str(y): national[y] for y in YEARS},
            "sources": {
                "hud_fha_forward_limits_2026": "https://apps.hud.gov/pub/chums/cy2026-forward-limits.txt",
                "hud_fha_forward_limits_2027": "https://apps.hud.gov/pub/chums/cy2027-forward-limits.txt",
                "hud_gse_limits_2026_crosscheck": "https://apps.hud.gov/pub/chums/cy2026-gse-limits.txt",
                "hud_gse_limits_2027_crosscheck": "https://apps.hud.gov/pub/chums/cy2027-gse-limits.txt",
                "hud_file_layouts": "https://apps.hud.gov/pub/chums/file_layouts.html",
                "fhfa_county_loan_limits_2026_csv": "https://www.fhfa.gov/document/d/cll/fullcountyloanlimitlist2026_hera-based_final_flat.csv",
                "fhfa_county_loan_limits_2027_csv": "https://www.fhfa.gov/document/d/cll/fullcountyloanlimitlist2027_hera-based_final_flat.csv",
                "fhfa_conforming_loan_limit_page": "https://www.fhfa.gov/data/conforming-loan-limit",
                "fhfa_2027_announcement": "https://www.fhfa.gov/news/news-release/fhfa-announces-conforming-loan-limit-for-2027",
                "hud_fha_mortgage_limits_lookup": "https://entp.hud.gov/idapp/html/hicostlook.cfm",
            },
            "license": "CC0-1.0 (the underlying figures are U.S. government works)",
            "disclaimer": "Compiled for educational purposes from official HUD and FHFA files. Not affiliated with or endorsed by HUD, FHA, FHFA, Fannie Mae, Freddie Mac, VA, or any government agency. Confirm current limits with the official sources before relying on them.",
        },
        "counties": counties,
    }
    with open(os.path.join(OUT, "florida-loan-limits.json"), "w") as f:
        json.dump(doc, f, indent=2)
        f.write("\n")
    print(f"wrote {len(rows)} rows ({len(counties)} counties x {len(YEARS)} years)")
    print(json.dumps(national))

if __name__ == "__main__":
    main()

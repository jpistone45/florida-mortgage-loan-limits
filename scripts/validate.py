#!/usr/bin/env python3
"""Validate data/florida-loan-limits.csv and data/florida-loan-limits.json."""
import csv, json, os, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXPECTED = {"001","003","005","007","009","011","013","015","017","019","021","023","027","029","031","033","035","037","039","041","043","045","047","049","051","053","055","057","059","061","063","065","067","069","071","073","075","077","079","081","083","085","086","087","089","091","093","095","097","099","101","103","105","107","109","111","113","115","117","119","121","123","125","127","129","131","133"}
YEARS = {"2026", "2027"}
LIMIT_COLS = [f"fha_limit_{u}_unit" for u in (1, 2, 3, 4)] + [f"fhfa_conforming_limit_{u}_unit" for u in (1, 2, 3, 4)]
errors = []

rows = list(csv.DictReader(open(os.path.join(HERE, "data/florida-loan-limits.csv"))))
keys = [(r["county_fips"], r["effective_year"]) for r in rows]
if len(keys) != len(set(keys)):
    errors.append("duplicate county/year rows in CSV")
for y in YEARS:
    got = {r["county_fips"] for r in rows if r["effective_year"] == y}
    if got != EXPECTED:
        errors.append(f"{y}: missing {sorted(EXPECTED - got)} extra {sorted(got - EXPECTED)}")
for r in rows:
    for c, v in r.items():
        if v is None or v.strip() == "":
            errors.append(f"missing value {c} in {r['fips']} {r['effective_year']}")
    for c in LIMIT_COLS:
        if not r[c].isdigit() or int(r[c]) <= 0:
            errors.append(f"bad limit {c}={r[c]!r} in {r['fips']} {r['effective_year']}")
    for pre in ("fha_limit", "fhfa_conforming_limit"):
        vals = [int(r[f"{pre}_{u}_unit"]) for u in (1, 2, 3, 4)]
        if vals != sorted(vals):
            errors.append(f"limits not increasing with unit count: {r['fips']} {r['effective_year']} {pre}")
    if r["fips"] != "12" + r["county_fips"]:
        errors.append(f"fips mismatch {r['fips']}")

doc = json.load(open(os.path.join(HERE, "data/florida-loan-limits.json")))
cs = doc["counties"]
fips = [c["county_fips"] for c in cs]
if len(fips) != len(set(fips)):
    errors.append("duplicate counties in JSON")
if set(fips) != EXPECTED:
    errors.append("JSON county set differs from the 67 Florida counties")
idx = {(r["county_fips"], r["effective_year"]): r for r in rows}
for c in cs:
    for y in YEARS:
        r = idx[(c["county_fips"], y)]
        for u in (1, 2, 3, 4):
            if c[y]["fha"][f"{u}_unit"] != int(r[f"fha_limit_{u}_unit"]):
                errors.append(f"JSON/CSV FHA mismatch {c['fips']} {y} {u}")
            if c[y]["fhfa_conforming"][f"{u}_unit"] != int(r[f"fhfa_conforming_limit_{u}_unit"]):
                errors.append(f"JSON/CSV FHFA mismatch {c['fips']} {y} {u}")

print(f"CSV rows: {len(rows)}; distinct counties: {len({r['county_fips'] for r in rows})}; JSON counties: {len(cs)}")
for y in sorted(YEARS):
    yr = [r for r in rows if r["effective_year"] == y]
    print(f"{y}: counties={len(yr)}, FHA above floor={sum(r['fha_high_cost']=='true' for r in yr)}, FHFA high-cost={sum(r['fhfa_high_cost']=='true' for r in yr)}")
if errors:
    print("FAILED"); [print(" -", e) for e in errors]; sys.exit(1)
print("OK: all 67 Florida counties present for 2026 and 2027, no duplicates, no missing values, JSON matches CSV.")

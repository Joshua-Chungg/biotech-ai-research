"""Week 5 Day 1: tidy a messy CSV and flag missing values.

All companies are invented. Educational, not investment advice.
"""
import csv
import io

import numpy as np

# Part 1: how often does a useless drug look good by luck?
rng = np.random.default_rng(42)
for patients, pass_mark in [(10, 7), (100, 70)]:
    trials = rng.integers(0, 2, size=(10_000, patients))  # rows = trials, columns = patients
    improved = trials.sum(axis=1)                         # patients improved in each trial
    print(patients, "patients:", (improved >= pass_mark).mean())

# Part 2: tidy the file
raw = """company,phase,enrolment,completion
 Alder Bio ,Phase 2,120,2027-03-01
BIRCH THERAPEUTICS,phase 3,,2027-09-15
cedar pharma,PHASE 2,85,
Dogwood Labs,phase 1,n/a,2026-12-31
"""
rows = list(csv.DictReader(io.StringIO(raw)))


def clean_row(row):
    clean = {}
    for key, value in row.items():
        clean[key] = value.strip()
    clean["company"] = clean["company"].title()
    clean["phase"] = clean["phase"].title()
    return clean


def find_missing(row):
    missing = []
    for key, value in row.items():
        if value in ["", "n/a", "TBC"]:  # exact text that counts as missing
            missing.append(key)
    return missing


for row in rows:
    c = clean_row(row)
    print(c["company"], "|", c["phase"], "| missing:", find_missing(c))

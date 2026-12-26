"""Week 5 Day 2: Bayes by simulation, and an overdue visit tracker in pandas.

All patients are invented. No real trial data. Educational, not investment advice.
"""
import io

import numpy as np
import pandas as pd

# Part 1: if a drug looks good in a trial, how likely is it to work?
for luck in [0.20, 0.01]:
    rng = np.random.default_rng(42)
    n = 100_000
    works = rng.random(n) < 0.10                 # 10% of drugs really work
    lucky = rng.random(n) < luck                 # useless drug looks good by luck
    caught = rng.random(n) < 0.80                # working drug looks good
    looks_good = np.where(works, caught, lucky)
    print(f"luck {luck:.0%}: {works[looks_good].mean():.1%} of good looking drugs work")

# Part 2: visit tracker
raw = """patient,visit_date,visit,sample
P001,2026-12-01,done,sent
P002,2026-12-10,scheduled,
P003,2026-12-18,scheduled,
P004,2027-01-05,scheduled,
P005,2026-12-15,done,
P006,2026-12-20,done,sent
"""
df = pd.read_csv(io.StringIO(raw))
df["visit_date"] = pd.to_datetime(df["visit_date"])
today = pd.Timestamp("2026-12-22")

past = df["visit_date"] < today
not_done = df["visit"] != "done"
overdue = df[past & not_done]
print("\nOverdue visits\n", overdue)
print("\nDays late\n", (today - overdue["visit_date"]).dt.days)

done = df["visit"] == "done"
no_sample = df["sample"].isna()
print("\nVisit done, no sample sent\n", df[done & no_sample])

print("\nStill to come\n", df[df["visit_date"] > today])
print("\nVisits by status\n", df["visit"].value_counts())

# Pipeline table: who is palazestrant up against?

*Educational, not investment advice.*

## Question
Which Phase 3 trials could compete with palazestrant (Olema Oncology) in HR+/HER2− breast cancer, and which of them test a new drug that targets the oestrogen receptor in the same advanced patients?

## My view

Three new oestrogen receptor drugs are already approved in the US, all only for patients with an ESR1 mutation. OPERA-01 tests palazestrant separately in patients with and without the mutation, so success in both groups would reach more patients, some with less competition. All three rivals also included both groups in their trials but were approved only for the mutated group, so I treat this as possible, not likely.

The rival I would watch most is vepdegestrant, because it was approved in May 2026 and works differently from the other approved pills.

If palazestrant works only in the mutated group, it would share that market with three approved drugs, which is closer to my halved peak sales case ($185m) than my base case ($451m). If it works in neither group, most of the value goes.

## Result
From 2,040 registry trials, 110 are in the table:

| Rival label | Meaning | Trials |
|---|---|---|
| reference | Palazestrant's own trials | 2 |
| direct | A new drug targeting the oestrogen receptor in advanced disease | 8 |
| indirect | A different type of drug for the same advanced patients | 51 |
| no | Everything else, mostly early disease | 49 |

**This makes competition look lighter than it is.** Under my conflict of interest policy I removed 25 trials for a conflicting sponsor and 4 for a conflicting drug (see [Limits](#limits)).

## Direct rivals

| NCT ID | Sponsor | Tested drug | Mechanism | Enrolment | Primary completion |
|---|---|---|---|---|---|
| NCT04975308 | Eli Lilly and Company | imlunestrant (alone and with abemaciclib) | oral oestrogen receptor degrader (SERD) * | 874 | 2024-06-24 |
| NCT05654623 | Pfizer | vepdegestrant (ARV-471) | oestrogen receptor degrader (PROTAC) * | 624 | 2025-01-31 |
| NCT06954961 | InventisBio Co., Ltd | D-0502 | oral oestrogen receptor degrader (SERD) * | 640 | 2026-11-30 |
| NCT05696626 | LeonaBio | lasofoxifene | selective oestrogen receptor modulator (SERM) * | 600 | 2027-04 |
| NCT05909397 | Pfizer | vepdegestrant (ARV-471) | oestrogen receptor degrader (PROTAC) * | 59 | 2027-06-30 |
| NCT06680921 | Jiangsu Simcere Pharmaceutical Co., Ltd. | SIM0270 (with everolimus) | oral oestrogen receptor degrader (SERD) * | 482 | 2028-08-31 |
| NCT07958743 | Forward Pharmaceuticals Co., Ltd. | FWD1802 | oral selective oestrogen receptor degrader (SERD) | 214 | 2029-12-31 |
| NCT08007987 | Jiangsu Simcere Pharmaceutical Co., Ltd. | sironestrant | unknown | 428 | 2030-07-31 |

\* From AI knowledge, not the registry. Not independently checked.

Sironestrant's mechanism is not stated in the registry. It is labelled direct because it is tested against fulvestrant, an oestrogen receptor drug, in ER+ advanced disease. Treat that label as provisional.

## Approved rivals
Three drugs in this class are already approved in the US. Dates and patient groups come from the FDA pages linked below, opened on 28 December 2026. The data is in [approved_rivals.csv](approved_rivals.csv).

| Drug | Approved | Used | Patient group | Source |
|---|---|---|---|---|
| elacestrant (Orserdu) | 27 Jan 2023 | alone | Postmenopausal women or adult men | [FDA](https://www.fda.gov/drugs/cancer-approvals/fda-approves-elacestrant-er-positive-her2-negative-esr1-mutated-advanced-or-metastatic-breast-cancer) |
| imlunestrant (Inluriyo) | 25 Sep 2025 | alone | Adults | [FDA](https://www.fda.gov/drugs/cancer-approvals/fda-approves-imlunestrant-er-positive-her2-negative-esr1-mutated-advanced-or-metastatic-breast) |
| vepdegestrant (Veppanu) | 1 May 2026 | alone | Adults | [FDA](https://www.fda.gov/drugs/cancer-approvals/fda-approves-vepdegestrant-er-positive-her2-negative-esr1-mutated-advanced-or-metastatic-breast) |
| imlunestrant (Inluriyo) | 18 Sep 2026 | with abemaciclib | Adults | [FDA](https://www.fda.gov/drugs/cancer-approvals/fda-approves-imlunestrant-combination-abemaciclib-er-positive-her2-negative-esr1-mutated-advanced-or) |

All four approvals are for ER-positive, HER2-negative, **ESR1-mutated** advanced or metastatic breast cancer that has progressed after at least one line of endocrine therapy.

This list covers three drugs I chose. It is not a complete list of approved competitors.

## How to run it
From the main project folder, with Python 3.9 or later:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install pandas requests
.venv/bin/python 04-pipeline-table/fetch_trials.py
.venv/bin/python 04-pipeline-table/build_table.py
```

`build_table.py` also needs two private files in the main project folder, which are not in this repo:

- `conflicts.txt`: one company name per line. Trials they sponsor or support are removed.
- `conflict_trials.txt`: one NCT ID per line. These trials are removed because of a conflicting drug.

**Because these lists are private, other people cannot rebuild my table exactly.** You can run the scripts with your own lists, but your counts will differ from mine.

The registry changes daily, so a new download can also change the counts. Any new trial is marked "not annotated" until someone labels it.

| File | What it is |
|---|---|
| `fetch_trials.py` | Downloads every matching trial from the ClinicalTrials.gov API (version 2) |
| `build_table.py` | Applies the filters, checks the quotes and writes the tables |
| `manual_decisions.csv` | My include and exclude decisions, with reasons |
| `annotations.csv` | Setting, tested drug, mechanism, rival label and evidence for each trial |
| `approved_rivals.csv` | FDA approvals for three rival drugs |
| `pipeline_table.csv` | The result: 110 trials |
| `needs_review.csv` | 10 trials whose HR+/HER2− wording is unclear |

## Filter counts
Data downloaded on 28 December 2026.

| Step | Trials left |
|---|---|
| Downloaded | 2,040 |
| 1. Phase 3 or Phase 2/3 | 312 |
| 2. Active, or completed with a primary completion date from January 2023 | 184 |
| 3. HR+ and HER2−, including my manual decisions | 141 |
| 4. At least one drug or biological, including one manual decision | 139 |
| 5. No conflicting lead sponsor or collaborator (25 removed) | 114 |
| 6. No conflicting drug (4 removed) | **110** |

At step 3, 24 trials were dropped as a different type of breast cancer or not relevant, and 17 were unclear. Of those 17, 5 were then removed for a conflicting sponsor and 2 for a conflicting drug, which leaves 10 in `needs_review.csv`.

## My manual decisions

| Trial | Decision | Reason |
|---|---|---|
| NCT06144944 | Include | HER2-low and HR+; I count HER2-low as HER2 negative |
| NCT06561607 | Include | HER2-low and HR+; I count HER2-low as HER2 negative |
| NCT03425838 (SONIA) | Include | HR+ advanced trial whose registry text does not state HER2 status |
| NCT06195709 | Include | ER+/HER2 negative; treatments are registered as "combination product" instead of drug |
| NCT06926868 | Exclude | HR-low rather than HR+ |
| NCT06966700 | Exclude | HR-low rather than HR+ |
| NCT00288002 | Exclude | Completed with no primary completion date; started in 2005 |

I also kept NCT06382948 as indirect. It tests everolimus added to elacestrant, and both arms receive elacestrant.

## Limits
- **Competition looks lighter than it is.** Under my [conflict of interest policy](../README.md#conflict-of-interest-policy) I removed 25 trials for a conflicting sponsor and 4 for a conflicting drug, plus 7 unclear trials (5 sponsor, 2 drug). I do not name the companies, trials or drugs. Do not read the 8 direct rivals as the full field.
- **Most mechanisms came from AI knowledge, not a source.** Of the 104 trials with a mechanism, 54 came from AI knowledge and 50 from registry text. The `mechanism_source` column shows which. Check any AI one before relying on it.
- **AI also assigned the labels.** Setting, tested drug and rival label were assigned by AI from the registry text. The script proves that each evidence quote is in the registry record, not that the label is right.
- **Some indirect trials do not test a new drug.** Three test the dose or timing of existing CDK4/6 inhibitors (NCT03425838, NCT06044623 and NCT06377852).
- **The conflict checks can miss things.** The sponsor filter matches company names only, so a subsidiary with a different name would not be caught. Conflicting drugs were identified by AI knowledge of who owns them, for the tested drug and its partner drugs, not comparison drugs. I kept older drugs that are now generic.
- **One registry, Phase 3 only.** Earlier phase drugs, and trials registered only outside ClinicalTrials.gov, are missing.
- **Registry entries can be out of date**, especially completion dates.

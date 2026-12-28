"""Filter raw_trials.json into a phase 3 HR+/HER2- breast cancer pipeline table.

Outputs, next to this script:
  pipeline_table.csv  trials that pass every filter
  needs_review.csv    trials whose HR+/HER2- wording is unclear, for a person to check

Inputs kept by hand, next to this script:
  manual_decisions.csv  trials a person chose to include or exclude, with the reason
  annotations.csv       setting, tested drug, mechanism and rival label for each trial

An "include" decision skips filters 3 and 4 only. Phase, status and conflict
filters still apply. Every registry quote in annotations.csv is checked against
raw_trials.json, and the build stops if a quote is not there.

Rival labels are measured against palazestrant:
  reference palazestrant's own trials
  direct    a new drug targeting the oestrogen receptor in advanced disease
  indirect  a different type of drug for the same advanced patients
  no        everything else

Two private lists in the main project folder are read but never committed:
  conflicts.txt        company names; trials they sponsor or support are removed
  conflict_trials.txt  NCT IDs of trials removed because of a conflicting drug
Nothing from either list is printed or written to a file.

Run from the project folder: .venv/bin/python 04-pipeline-table/build_table.py
"""
import re
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
RAW = HERE / "raw_trials.json"
TABLE = HERE / "pipeline_table.csv"
REVIEW = HERE / "needs_review.csv"
CONFLICTS = HERE.parent / "conflicts.txt"
CONFLICT_TRIALS = HERE.parent / "conflict_trials.txt"
DECISIONS = HERE / "manual_decisions.csv"
ANNOTATIONS = HERE / "annotations.csv"
CHECK_ID = "NCT06016738"
REFERENCE_DRUG = "palazestrant"

ACTIVE = {"RECRUITING", "NOT_YET_RECRUITING", "ACTIVE_NOT_RECRUITING", "ENROLLING_BY_INVITATION"}
COMPLETED_FROM = "2023-01"  # dates look like 2023-01 or 2023-01-15, so text order is date order
DRUG_TYPES = {"DRUG", "BIOLOGICAL"}
COLUMNS = ["NCT ID", "Title", "Sponsor", "Sponsor type", "Drugs", "Phase", "Status",
           "Enrolment", "Primary completion date"]
NOTE_COLUMNS = ["setting", "tested_drug", "mechanism", "mechanism_source", "rival", "evidence"]

# --- Wording patterns for filter 3 ------------------------------------------
HER2 = (r"(?:\b(?:c-?)?(?:HER[- ]?2|ERBB-?2)(?:[/-]?neu)?"
        r"|human epidermal growth factor(?: receptor)?[- ]?(?:type )?2)(?:\s*\(HER-?2[^)]{0,6}\))?")
PLUS = r"\s*\)?\s*(?:\+|\(\s*\+\s*\)|-?\s*positiv|-?\s*pos\b)"
# A minus sign only counts when no letter follows: "HER2-," yes, "HER2-targeted" no.
MINUS = r"\s*\)?(?:\s*\(\s*-\s*\)|[\s-]*negativ|[\s-]*neg\b|-(?![A-Za-z0-9]))"
RECEPTOR = (r"(?:(?<![A-Za-z0-9])(?:HoR|HR|ER)(?![A-Za-z0-9])"
            r"|(?i:hormon(?:e|al)[- ]receptors?|o?estrogen[- ]receptors?))(?:\s*\([^)]{1,15}\))?")
AND_PR = (r"(?:\s*(?:and\s*/\s*or|and|or|/|,)\s*"
          r"(?:PR|PgR|(?i:progesterone[- ]receptors?))(?:\s*\([^)]{1,15}\))?)?")

HR_POSITIVE = re.compile(
    rf"{RECEPTOR}{AND_PR}(?i:{PLUS})|(?<!non-)(?<!non )(?i:\bluminal\b(?![- ]+androgen))")
HR_LOW = re.compile(rf"{RECEPTOR}[\s)-]*(?i:low)\b")
HER2_NEGATIVE = re.compile(rf"(?:{HER2}{MINUS}|negative for {HER2})", re.I)
HER2_POSITIVE = re.compile(rf"{HER2}{PLUS}", re.I)
TRIPLE_NEGATIVE = re.compile(r"triple[- ]negative|\bTNBC\b", re.I)
HR_MENTION = re.compile(rf"{RECEPTOR}|(?i:\bluminal\b|hormone[- ](?:sensitive|responsive|dependent))")
HER2_MENTION = re.compile(HER2, re.I)
NEARBY = 200  # characters allowed between the two phrases


def tidy(text):
    """Make dash and plus characters uniform and drop the site's backslashes."""
    text = re.sub(r"[\u2010-\u2015\u2212\uFE63\uFF0D]", "-", text or "")
    return text.replace("\uFF0B", "+").replace("\\", "")


def near_each_other(text):
    hr = [m.start() for m in HR_POSITIVE.finditer(text)]
    her2 = [m.start() for m in HER2_NEGATIVE.finditer(text)]
    return any(abs(a - b) <= NEARBY for a in hr for b in her2)


def classify(row):
    """Return (verdict, reason), where verdict is 'yes', 'unclear' or 'no'."""
    heading = tidy("\n".join([row.title, row.official_title, " | ".join(row.conditions)]))
    # Wording under "Exclusion criteria" describes who can NOT join.
    parts = re.split(r"exclusion criteria", tidy(row.eligibility), maxsplit=1, flags=re.I)
    main = "\n".join([heading, tidy(row.summary), parts[0]])
    everything = "\n".join([main, *parts[1:]])

    if near_each_other(heading):
        return "yes", "both in title or conditions"
    other_type = HER2_POSITIVE.search(heading) or TRIPLE_NEGATIVE.search(heading)
    if near_each_other(main):
        if other_type:
            return "unclear", "says both, but title or conditions name another subtype"
        if HER2_POSITIVE.search(main) or TRIPLE_NEGATIVE.search(main):
            return "unclear", "says both, but also covers HER2+ or triple negative"
        return "yes", "both in summary or inclusion criteria"

    hr, her2 = HR_POSITIVE.search(main), HER2_NEGATIVE.search(main)
    if hr and her2:
        return "unclear", "says both, but in separate places"
    if her2 and HR_LOW.search(main):
        return "unclear", "HER2 negative, but only HR-low rather than HR+"
    if other_type:
        return "no", "about another subtype"
    if hr:
        return "unclear", "HR+ is clear, HER2 negative is not"
    if her2:
        return "unclear", "HER2 negative is clear, HR+ is not"
    if not HR_MENTION.search(everything) or not HER2_MENTION.search(everything):
        return "no", "never mentions one of the two"
    return "unclear", "mentions both receptors without a clear + or -"


# --- Conflicts ---------------------------------------------------------------
def load_conflicts():
    names = [n.strip() for n in CONFLICTS.read_text(encoding="utf-8").splitlines() if n.strip()]
    if not names:
        raise SystemExit("conflicts.txt is empty, so nothing was built.")
    return names


def load_conflict_trials():
    ids = set(CONFLICT_TRIALS.read_text(encoding="utf-8").split())
    if not ids or not all(re.fullmatch(r"NCT\d{8}", i) for i in ids):
        raise SystemExit("conflict_trials.txt must hold one NCT ID per line, so nothing was built.")
    return ids


def conflict_pattern(names):
    """Match whole names in any capitals, treating '&' and 'and' as the same."""
    options = [re.escape(n).replace(r"\ ", r"\s+").replace(r"\&", "(?:&|and)") for n in names]
    return re.compile(r"(?<!\w)(?:" + "|".join(options) + r")(?!\w)", re.I)


# --- Reading -----------------------------------------------------------------
def flatten(study):
    p = study["protocolSection"]
    ident, status = p["identificationModule"], p["statusModule"]
    design, sponsors = p.get("designModule", {}), p["sponsorCollaboratorsModule"]
    interventions = p.get("armsInterventionsModule", {}).get("interventions", [])
    lead = sponsors["leadSponsor"]
    return {
        "nct_id": ident["nctId"],
        "title": ident.get("briefTitle", ""),
        "official_title": ident.get("officialTitle", ""),
        "conditions": p.get("conditionsModule", {}).get("conditions", []),
        "summary": p.get("descriptionModule", {}).get("briefSummary", ""),
        "eligibility": p.get("eligibilityModule", {}).get("eligibilityCriteria", ""),
        "sponsor": lead["name"],
        "sponsor_type": "company" if lead.get("class") == "INDUSTRY" else "other",
        "all_sponsors": [lead["name"]] + [c["name"] for c in sponsors.get("collaborators", [])],
        "drugs": [i["name"] for i in interventions if i.get("type") in DRUG_TYPES],
        "combinations": [i["name"] for i in interventions if i.get("type") == "COMBINATION_PRODUCT"],
        "phases": design.get("phases", []),
        "status": status["overallStatus"],
        "enrolment": design.get("enrollmentInfo", {}).get("count"),
        "completion": status.get("primaryCompletionDateStruct", {}).get("date"),
    }


def load_decisions():
    """Return the sets of trial IDs to include and to exclude."""
    d = pd.read_csv(DECISIONS)
    if d.nct_id.duplicated().any() or not d.decision.isin(["include", "exclude"]).all() or d.reason.isna().any():
        raise SystemExit("manual_decisions.csv needs one row per trial, include or exclude, and a reason.")
    return set(d.nct_id[d.decision.eq("include")]), set(d.nct_id[d.decision.eq("exclude")])


def registry_text(study):
    """All text in a record, one value per line, in lower case with even spacing."""
    values = []

    def walk(node):
        if isinstance(node, dict):
            node = node.values()
        if isinstance(node, str):
            values.append(" ".join(tidy(node).lower().split()))
        elif not isinstance(node, (int, float, bool, type(None))):
            for item in node:
                walk(item)

    walk(study["protocolSection"])
    return "\n".join(values)


def load_annotations(studies):
    """Read annotations.csv and stop if a quote or label does not hold up."""
    notes = pd.read_csv(ANNOTATIONS, keep_default_na=False)
    text = {}
    by_id = {s["protocolSection"]["identificationModule"]["nctId"]: s for s in studies}

    def quoted(nct_id, phrase):
        if nct_id not in text:
            text[nct_id] = registry_text(by_id[nct_id]) if nct_id in by_id else ""
        return " ".join(tidy(phrase).lower().split()) in text[nct_id]

    problems = [f"{i}: listed twice" for i in notes.nct_id[notes.nct_id.duplicated()]]
    for n in notes.itertuples():
        for phrase in n.evidence.split(" | "):
            if not phrase or not quoted(n.nct_id, phrase):
                problems.append(f"{n.nct_id}: evidence not in registry: {phrase!r}")
        if n.mechanism_source == "registry" and not (
                n.mechanism_quote and quoted(n.mechanism_quote_from, n.mechanism_quote)):
            problems.append(f"{n.nct_id}: mechanism quote not in {n.mechanism_quote_from}")
        if n.mechanism_source not in {"registry", "AI knowledge", "none"}:
            problems.append(f"{n.nct_id}: unknown mechanism_source")
        if n.setting not in {"early", "advanced", "unclear"} or n.rival not in {"reference", "direct", "indirect", "no"}:
            problems.append(f"{n.nct_id}: unknown setting or rival label")
        is_reference = REFERENCE_DRUG in n.tested_drug.lower()
        if is_reference != (n.rival == "reference") or (
                n.rival in {"direct", "indirect"} and n.setting != "advanced"):
            problems.append(f"{n.nct_id}: rival label breaks the rules")
    if problems:
        raise SystemExit("annotations.csv has problems:\n  " + "\n  ".join(problems))
    return notes.set_index("nct_id")[NOTE_COLUMNS]


def to_output(df):
    return pd.DataFrame({
        "NCT ID": df.nct_id,
        "Title": df.title,
        "Sponsor": df.sponsor,
        "Sponsor type": df.sponsor_type,
        # Trials included by hand may only list combination products.
        "Drugs": df.drugs.where(df.drugs.map(len) > 0, df.combinations).str.join("; "),
        "Phase": df.phases.map(lambda x: "Phase " + "/".join(v[-1] for v in x)),
        "Status": df.status.str.replace("_", " ").str.capitalize(),
        "Enrolment": df.enrolment.astype("Int64"),
        "Primary completion date": df.completion,
    }, columns=COLUMNS)


def hold_back_named_rows(out, pattern, label):
    """Keep rows that contain a conflict name out of the file, and report them masked."""
    hit = out.astype(str).apply(lambda col: col.str.contains(pattern)).any(axis=1)
    for _, row in out[hit].iterrows():
        print(f"\nHELD BACK from {label}, a conflicts.txt name appears in this row:")
        for column, value in row.items():
            print(f"  {column}: {pattern.sub('[CONFLICT NAME]', str(value))}")
    return out[~hit]


def main():
    pattern = conflict_pattern(load_conflicts())
    raw = pd.read_json(RAW, typ="series", convert_dates=False)
    df = pd.DataFrame([flatten(s) for s in raw["studies"]])
    print(f"Downloaded trials:            {len(df)}")

    df = df[df.phases.map(lambda x: "PHASE3" in x)]
    print(f"1. Phase 3 or 2/3:            {len(df)}")

    completed = df.status.eq("COMPLETED")
    undated = df[completed & df.completion.isna()]
    df = df[df.status.isin(ACTIVE) | (completed & df.completion.fillna("").ge(COMPLETED_FROM))]
    print(f"2. Active or completed 2023+: {len(df)}")
    if len(undated):
        print(f"   (dropped, completed with no date: {', '.join(undated.nct_id)})")

    verdicts = [classify(r) for r in df.itertuples()]
    df = df.assign(verdict=[v for v, _ in verdicts], reason=[r for _, r in verdicts])
    include, exclude = load_decisions()
    missing = include - set(df.nct_id)
    if missing:
        print(f"   WARNING: cannot include, failed filter 1 or 2: {', '.join(sorted(missing))}")
    df = df[~df.nct_id.isin(exclude)]
    df.loc[df.nct_id.isin(include), "verdict"] = "yes"
    review = df[df.verdict.eq("unclear")]
    dropped = df[df.verdict.eq("no")]
    df = df[df.verdict.eq("yes")]
    print(f"3. HR+ and HER2-:             {len(df)}   (includes manual decisions; unclear: {len(review)}, no: {len(dropped)})")

    has_drug = lambda d: d[d.drugs.map(len).gt(0) | d.nct_id.isin(include)]
    df, review = has_drug(df), has_drug(review)
    print(f"4. Has a drug or biological:  {len(df)}   (unclear: {len(review)})")

    no_conflict = lambda d: d[~d.all_sponsors.map(lambda s: any(pattern.search(n) for n in s))]
    before, before_review = len(df), len(review)
    df, review = no_conflict(df), no_conflict(review)
    print(f"5. No conflict sponsor:       {len(df)}   (removed {before - len(df)}; "
          f"unclear: {len(review)}, removed {before_review - len(review)})")

    blocked = load_conflict_trials()
    no_blocked = lambda d: d[~d.nct_id.isin(blocked)]
    before, before_review = len(df), len(review)
    df, review = no_blocked(df), no_blocked(review)
    print(f"6. No conflict drug:          {len(df)}   (removed {before - len(df)}; "
          f"unclear: {len(review)}, removed {before_review - len(review)})")

    order = {"by": ["completion", "nct_id"], "na_position": "last"}
    df, review = df.sort_values(**order), review.sort_values(**order)
    table = to_output(df).join(load_annotations(raw["studies"]), on="NCT ID")
    new = table["NCT ID"][table.rival.isna()]
    if len(new):
        print(f"WARNING: no annotation yet, labels left as 'not annotated': {', '.join(new)}")
        table[NOTE_COLUMNS] = table[NOTE_COLUMNS].fillna("not annotated")
    table = hold_back_named_rows(table, pattern, TABLE.name)
    review_out = to_output(review)
    review_out.insert(1, "Why unclear", review.reason)
    review_out = hold_back_named_rows(review_out, pattern, REVIEW.name)

    table.to_csv(TABLE, index=False)
    review_out.to_csv(REVIEW, index=False)
    print(f"\nSaved {len(table)} trials to {TABLE.name} and {len(review_out)} to {REVIEW.name}")
    print(f"{CHECK_ID} in table: {'yes' if CHECK_ID in set(table['NCT ID']) else 'NO'}")

    print("\nRival labels:")
    print(table.rival.value_counts().to_string())
    print("\nMechanism sources:")
    print(table.mechanism_source.value_counts().to_string())
    print("\nDirect rivals:")
    shown = ["NCT ID", "Sponsor", "tested_drug", "mechanism", "mechanism_source", "Enrolment",
             "Primary completion date"]
    print(table.loc[table.rival.eq("direct"), shown].to_string(index=False))


if __name__ == "__main__":
    main()

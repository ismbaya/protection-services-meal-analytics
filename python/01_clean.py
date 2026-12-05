"""
01_clean.py - clean the protection services beneficiary survey (Borno and Yobe).

Reads data/raw/beneficiary_survey_raw.xlsx and writes data/clean/beneficiaries_clean.csv
plus docs/data_quality_log.csv. Run from the repo root: python python/01_clean.py
"""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
(ROOT / "data" / "clean").mkdir(parents=True, exist_ok=True)
log = []


def note(i, field, issue, before, after, action):
    log.append({"beneficiary_id": df.at[i, "beneficiary_id"], "field": field, "issue": issue,
                "value_before": before, "value_after": after, "action": action})


df = pd.read_excel(ROOT / "data" / "raw" / "beneficiary_survey_raw.xlsx")
df.columns = df.columns.str.strip().str.lower()

# Trim text and standardise case
for c in df.columns:
    if df[c].dtype != "int64":
        df[c] = df[c].where(df[c].isna(), df[c].astype(str).str.strip())

# Structural checks
assert df["beneficiary_id"].is_unique, "duplicate beneficiary IDs"
valid_lga = {"Borno": {"Jere", "MMC"}, "Yobe": {"Damaturu", "Fune"}}
bad = [i for i in df.index if df.at[i, "lga"] not in valid_lga.get(df.at[i, "state"], set())]
assert not bad, f"LGA does not belong to state in rows {bad}"
assert df["satisfaction_score"].between(1, 5).all(), "satisfaction score outside 1-5"

# Skip logic: a referral service type only applies when a referral was made
no_ref = df["protection_incident_referral"] == "No"
for i in df.index[no_ref & df["referral_service_type"].notna()]:
    note(i, "referral_service_type", "Service type recorded but no referral made",
         df.at[i, "referral_service_type"], "Not applicable", "Recoded (skip logic), raised with data collectors")
df.loc[no_ref, "referral_service_type"] = "Not applicable"
missing = (~no_ref) & df["referral_service_type"].isna()
for i in df.index[missing]:
    note(i, "referral_service_type", "Referral made but service type blank", None, "Not recorded", "Filled with label")
df.loc[missing, "referral_service_type"] = "Not recorded"

# Safeguarding check: children under 15 recorded in livelihood activities
df["age_band"] = np.where(df["age_group"].isin(["10-14", "15-17"]), "Child (10-17)", "Adult (18+)")
child_work = (df["age_group"] == "10-14") & (df["livelihood_participation"] == "Yes")
for i in df.index[child_work]:
    note(i, "livelihood_participation", "Child aged 10-14 recorded in livelihood activity", "Yes", "Yes",
         "Kept, flagged for protection follow-up")
df["flag_child_livelihood"] = np.where(child_work, "Yes", "No")

# Derived fields
df["satisfied"] = np.where(df["satisfaction_score"] >= 4, "Yes", "No")
df["satisfaction_level"] = df["satisfaction_score"].map(
    {1: "1 Very dissatisfied", 2: "2 Dissatisfied", 3: "3 Neutral", 4: "4 Satisfied", 5: "5 Very satisfied"})
df["lga"] = df["lga"].replace({"MMC": "Maiduguri (MMC)"})
age_order = {"10-14": 1, "15-17": 2, "18-24": 3, "25-34": 4, "35-49": 5}
df["age_group_order"] = df["age_group"].map(age_order)

df.to_csv(ROOT / "data" / "clean" / "beneficiaries_clean.csv", index=False)
pd.DataFrame(log).to_csv(ROOT / "docs" / "data_quality_log.csv", index=False)
print(f"rows: {len(df)} | issues logged: {len(log)}")
print(pd.DataFrame(log)["issue"].value_counts().to_string())

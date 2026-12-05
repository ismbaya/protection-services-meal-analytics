"""03_build_excel.py - formula-driven Excel dashboard: excel/protection_dashboard.xlsx"""
from pathlib import Path
import pandas as pd
from excel_dashboard import Dashboard

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data" / "clean" / "beneficiaries_clean.csv").drop(columns=["age_group_order"])

d = Dashboard("Protection services monitoring | Borno and Yobe beneficiary survey",
              f"{len(df)} beneficiaries in 4 LGAs. Access, referral and satisfaction indicators, disaggregated by sex, age, disability and displacement.",
              df, [("State", "state"), ("Sex", "sex"), ("Displacement status", "displacement_status")])

d.kpis([
    ("Beneficiaries", d.count(), "#,##0"),
    ("Accessed psychosocial support", d.metric("pct", "psychosocial_support_access"), "0.0%"),
    ("Referred for a protection incident", d.metric("pct", "protection_incident_referral"), "0.0%"),
    ("Average satisfaction (1-5)", d.metric("avg", "satisfaction_score"), "0.00"),
    ("Satisfied (score 4-5)", d.metric("pct", "satisfied"), "0.0%"),
    ("Persons with disability", d.metric("pct", "disability_status"), "0.0%"),
])
d.summary("Access and referral by LGA", "lga", sorted(df.lga.unique()), [
    ("Psychosocial support", "pct", "psychosocial_support_access", "Yes", None, "0.0%"),
    ("Referred", "pct", "protection_incident_referral", "Yes", None, "0.0%"),
    ("Satisfied", "pct", "satisfied", "Yes", None, "0.0%"),
], chart="bar", fmt_chart="0%")
ref = df.loc[df.protection_incident_referral == "Yes", "referral_service_type"].value_counts().index.tolist()
d.summary("Referrals by service type", "referral_service_type", ref, [
    ("Referrals", "count", None, None, None, "#,##0")], chart="bar", horizontal=True)
d.summary("Access by displacement status", "displacement_status", ["IDP", "Returnee", "Host Community"], [
    ("Psychosocial support", "pct", "psychosocial_support_access", "Yes", None, "0.0%"),
    ("Livelihood participation", "pct", "livelihood_participation", "Yes", None, "0.0%"),
], chart="bar", fmt_chart="0%")
d.summary("Satisfaction score distribution", "satisfaction_level", sorted(df.satisfaction_level.unique()), [
    ("Beneficiaries", "count", None, None, None, "#,##0")], chart="bar")
d.summary("Disability gap", "disability_status", ["Yes", "No"], [
    ("Psychosocial support", "pct", "psychosocial_support_access", "Yes", None, "0.0%"),
    ("Satisfied", "pct", "satisfied", "Yes", None, "0.0%"),
], chart="bar", fmt_chart="0%", chart_title="Access and satisfaction by disability status")
d.summary("Beneficiaries by age group", "age_group", ["10-14", "15-17", "18-24", "25-34", "35-49"], [
    ("Beneficiaries", "count", None, None, None, "#,##0")], chart="bar")
d.add_notes([
    ("Source", "Beneficiary survey from a protection programme in Borno (Jere, MMC) and Yobe (Damaturu, Fune). Training dataset; IDs only, no names."),
    ("Cleaning", "Referral service type recoded to 'Not applicable' where no referral was made (96 records) and 'Not recorded' where a referral had no type (14). "
                 "12 children aged 10-14 recorded in livelihood activities were flagged for protection follow-up. See docs/data_quality_log.csv."),
    ("Satisfied", "Satisfaction score of 4 or 5 on a 1-5 scale."),
    ("Psychosocial support", "Share of beneficiaries who report accessing psychosocial support services."),
    ("Referred", "Share of beneficiaries referred for a protection incident."),
    ("Filters", "Yellow cells on the Dashboard are drop-downs; 'All' removes the filter."),
])
d.save(ROOT / "excel" / "protection_dashboard.xlsx")
print("saved")

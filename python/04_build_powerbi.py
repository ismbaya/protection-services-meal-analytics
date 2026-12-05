"""
04_build_powerbi.py - generate powerbi/ProtectionDashboard.pbip.
In Power BI Desktop set the DataFolder parameter to this repo's data/clean/ folder, then Refresh.
"""
from pathlib import Path
import pbip_builder as pb

ROOT = Path(__file__).resolve().parents[1]
T = "beneficiaries"
cols = [("beneficiary_id", "string"), ("state", "string"), ("lga", "string"), ("sex", "string"),
        ("age_group", "string"), ("disability_status", "string"), ("displacement_status", "string"),
        ("livelihood_participation", "string"), ("school_attendance", "string"),
        ("psychosocial_support_access", "string"), ("protection_incident_referral", "string"),
        ("referral_service_type", "string"), ("satisfaction_score", "int64"), ("age_band", "string"),
        ("flag_child_livelihood", "string"), ("satisfied", "string"), ("satisfaction_level", "string"),
        ("age_group_order", "int64")]
yes = lambda col: f'DIVIDE(CALCULATE([Total Beneficiaries], {T}[{col}] = "Yes"), [Total Beneficiaries])'
M = [
    ("Total Beneficiaries", f"COUNTROWS({T})", "#,0", "Reach"),
    ("Female %", f'DIVIDE(CALCULATE([Total Beneficiaries], {T}[sex] = "Female"), [Total Beneficiaries])', "0.0%", "Reach"),
    ("Disability %", yes("disability_status"), "0.0%", "Reach"),
    ("PSS Access %", yes("psychosocial_support_access"), "0.0%", "Protection"),
    ("Referred %", yes("protection_incident_referral"), "0.0%", "Protection"),
    ("Referrals", f'CALCULATE([Total Beneficiaries], {T}[protection_incident_referral] = "Yes")', "#,0", "Protection"),
    ("Livelihood Participation %", yes("livelihood_participation"), "0.0%", "Protection"),
    ("Children In School %", f'CALCULATE({yes("school_attendance")}, {T}[age_band] = "Child (10-17)")', "0.0%", "Protection"),
    ("Avg Satisfaction", f"AVERAGE({T}[satisfaction_score])", "0.00", "Accountability"),
    ("Satisfied %", yes("satisfied"), "0.0%", "Accountability"),
    ("Dissatisfied %", f'DIVIDE(CALCULATE([Total Beneficiaries], {T}[satisfaction_score] <= 2), [Total Beneficiaries])', "0.0%", "Accountability"),
    ("Child Livelihood Flags", f'CALCULATE([Total Beneficiaries], {T}[flag_child_livelihood] = "Yes")', "#,0", "Safeguarding"),
]
measures = [{"name": n, "dax": d, "format": f, "folder": g} for n, d, f, g in M]
c = lambda col: ("column", T, col)
m = lambda name: ("measure", name)
slicers = [
    {"type": "slicer", "pos": (20, 10, 300, 70), "title": "State", "fields": {"Values": [c("state")]}},
    {"type": "slicer", "pos": (330, 10, 300, 70), "title": "LGA", "fields": {"Values": [c("lga")]}},
    {"type": "slicer", "pos": (640, 10, 300, 70), "title": "Sex", "fields": {"Values": [c("sex")]}},
    {"type": "slicer", "pos": (950, 10, 310, 70), "title": "Displacement status", "fields": {"Values": [c("displacement_status")]}},
]
pages = [
    {"name": "Protection overview", "visuals": slicers + pb.kpi_row(
        ["Total Beneficiaries", "PSS Access %", "Referred %", "Avg Satisfaction", "Satisfied %", "Disability %"], y=90) + [
        {"type": "clusteredColumnChart", "pos": (20, 215, 820, 245), "title": "Access, referral and satisfaction by LGA",
         "fields": {"Category": [c("lga")], "Y": [m("PSS Access %"), m("Referred %"), m("Satisfied %")]}},
        {"type": "donutChart", "pos": (850, 215, 410, 245), "title": "Beneficiaries by displacement status",
         "fields": {"Category": [c("displacement_status")], "Y": [m("Total Beneficiaries")]}},
        {"type": "clusteredBarChart", "pos": (20, 470, 620, 240), "title": "Referrals by service type",
         "fields": {"Category": [c("referral_service_type")], "Y": [m("Referrals")]}, "sort": m("Referrals")},
        {"type": "clusteredColumnChart", "pos": (650, 470, 610, 240), "title": "Satisfaction score distribution",
         "fields": {"Category": [c("satisfaction_level")], "Y": [m("Total Beneficiaries")]}},
    ]},
    {"name": "Inclusion and safeguarding", "visuals": slicers + pb.kpi_row(
        ["Female %", "Children In School %", "Livelihood Participation %", "Dissatisfied %", "Child Livelihood Flags"], y=90) + [
        {"type": "clusteredColumnChart", "pos": (20, 215, 620, 260), "title": "Access and satisfaction by disability status",
         "fields": {"Category": [c("disability_status")], "Y": [m("PSS Access %"), m("Satisfied %")]}},
        {"type": "clusteredColumnChart", "pos": (650, 215, 610, 260), "title": "Psychosocial support access by age group and sex",
         "fields": {"Category": [c("age_group")], "Series": [c("sex")], "Y": [m("PSS Access %")]}},
        {"type": "tableEx", "pos": (20, 485, 1240, 225), "title": "LGA indicator table",
         "fields": {"Values": [c("state"), c("lga"), m("Total Beneficiaries"), m("PSS Access %"), m("Referred %"),
                               m("Livelihood Participation %"), m("Avg Satisfaction"), m("Satisfied %")]}},
    ]},
]
pb.build(ROOT / "powerbi", "ProtectionDashboard", [{"name": T, "csv": "beneficiaries_clean.csv", "columns": cols,
          "sort_by": {"age_group": "age_group_order"}, "hidden": ["age_group_order"]}],
         measures, pages,
         data_folder=r"C:\Users\Simon Mbaya James\Documents\GitHub\protection-services-meal-analytics\data\clean" + "\\")
print("Power BI project written")

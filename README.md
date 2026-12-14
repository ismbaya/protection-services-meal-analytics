# Protection services monitoring: Borno and Yobe beneficiary survey

A MEAL analytics project on 196 beneficiaries of a protection programme in four LGAs of Borno (Jere, Maiduguri) and Yobe (Damaturu, Fune). It tracks access to psychosocial support, protection referrals and beneficiary satisfaction, and disaggregates each by sex, age, disability and displacement status. Python cleans and checks the data, SQL defines the indicators, and the results are shown in Excel and Power BI.

![Excel dashboard](docs/images/excel_dashboard.png)

## What the data says

- 62% of beneficiaries accessed psychosocial support and 37% were referred after a protection incident.
- Satisfaction is low: the average score is 2.9 out of 5 and only 39% scored 4 or 5. Maiduguri (55% satisfied) is well ahead of Jere (33%).
- In Jere, more than half of IDP and returnee respondents gave a score of 1 or 2. That is where a feedback follow-up should start.
- People with a disability were less likely to reach psychosocial support (50% against 65%) and less likely to be satisfied (33% against 40%).
- Education support was the most common referral, followed by MHPSS and child protection.
- Only 60% of children aged 10 to 17 attend school.

## Data quality and safeguarding

`python/01_clean.py` writes each change to `docs/data_quality_log.csv` (122 entries).

| Issue | Records | What I did |
|---|---|---|
| Referral service type filled in although no referral was made | 96 | Skip logic: set to "Not applicable", raised with data collectors |
| Referral made but service type blank | 14 | Labelled "Not recorded" |
| Children aged 10 to 14 recorded in livelihood activities | 12 | Kept and flagged for the protection team (`safeguarding_followup` query) |

The script also stops if an ID repeats, an LGA sits in the wrong state, or a satisfaction score falls outside 1 to 5. Programme names and ID prefixes were removed from the published file.

## Power BI dashboard

The report is in [`powerbi/ProtectionDashboard.pbix`](powerbi/ProtectionDashboard.pbix) (also saved as a Power BI project, `.pbip`, in the same folder).

**Protection overview**

![Protection overview](powerbi/screens/page1-protection-overview.png)

**Inclusion and safeguarding**

![Inclusion and safeguarding](powerbi/screens/page2-inclusion-safeguarding.png)

To refresh, open the .pbix, go to Transform data > Edit parameters, and set DataFolder to the data\clean folder wherever you cloned this repo, ending with a backslash. It ships set to `C:\PortfolioData\protection-services-meal-analytics\data\clean\`.

## How it is built

| Step | Tool | Files |
|---|---|---|
| Clean and check | Python (pandas) | `python/01_clean.py` |
| Query | SQL (SQLite, PostgreSQL-compatible) | `sql/01_schema.sql`, `sql/02_indicator_views.sql`, `sql/03_analysis_queries.sql` |
| Visualise | Excel | `excel/protection_dashboard.xlsx` |
| Visualise | Power BI | `powerbi/ProtectionDashboard.pbip` |

SQL covers the logframe-style indicator views, disaggregation by displacement and sex, a disability gap check in the spirit of the Washington Group questions, referral mix using window functions, and a safeguarding follow-up list. Every query result is in `outputs/sql_results/`.

The Excel dashboard filters by state, sex and displacement status with formula-driven tiles and charts. The Power BI project has 12 DAX measures and two pages (protection overview; inclusion and safeguarding). Age groups sort in age order through a sort-by column.

To open the Power BI project: open the `.pbip` file in Power BI Desktop, set the `DataFolder` parameter (Transform data > Edit parameters) to your local `data\clean\` folder ending with a backslash, then Refresh.

## Run it yourself

```bash
pip install -r requirements.txt
python run_all.py
```

## How AI was used

I used Claude to draft parts of the Python and SQL. I checked the results against the raw file and the SQL outputs. The data holds IDs only, and no personal data was shared with the AI tool.

## Author

Simon Mbaya James, MEAL and data analyst. [LinkedIn](https://www.linkedin.com/in/ismbaya) | [Portfolio](https://linktr.ee/ismbaya)

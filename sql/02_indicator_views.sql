-- 02_indicator_views.sql
-- Protection and accountability indicators, defined once and reused by every output.

DROP VIEW IF EXISTS v_indicators_overall;
CREATE VIEW v_indicators_overall AS
SELECT COUNT(*)                                                                        AS beneficiaries,
       ROUND(100.0 * SUM(CASE WHEN sex = 'Female' THEN 1 ELSE 0 END) / COUNT(*), 1)    AS pct_female,
       ROUND(100.0 * SUM(CASE WHEN disability_status = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 1) AS pct_disability,
       ROUND(100.0 * SUM(CASE WHEN psychosocial_support_access = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 1) AS pct_pss_access,
       ROUND(100.0 * SUM(CASE WHEN protection_incident_referral = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 1) AS pct_referred,
       ROUND(AVG(satisfaction_score), 2)                                               AS avg_satisfaction,
       ROUND(100.0 * SUM(CASE WHEN satisfied = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 1) AS pct_satisfied,
       ROUND(100.0 * SUM(CASE WHEN age_band = 'Child (10-17)' AND school_attendance = 'Yes' THEN 1 ELSE 0 END)
             / NULLIF(SUM(CASE WHEN age_band = 'Child (10-17)' THEN 1 ELSE 0 END), 0), 1) AS pct_children_in_school
FROM beneficiaries;

DROP VIEW IF EXISTS v_lga_indicators;
CREATE VIEW v_lga_indicators AS
SELECT state, lga,
       COUNT(*)                                                                        AS beneficiaries,
       ROUND(100.0 * SUM(CASE WHEN psychosocial_support_access = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 1) AS pct_pss_access,
       ROUND(100.0 * SUM(CASE WHEN protection_incident_referral = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 1) AS pct_referred,
       ROUND(100.0 * SUM(CASE WHEN livelihood_participation = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 1) AS pct_livelihoods,
       ROUND(AVG(satisfaction_score), 2)                                               AS avg_satisfaction,
       ROUND(100.0 * SUM(CASE WHEN satisfied = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 1) AS pct_satisfied
FROM beneficiaries
GROUP BY state, lga;

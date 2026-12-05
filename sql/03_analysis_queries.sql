-- 03_analysis_queries.sql
-- Named queries; results saved to outputs/sql_results/ by python/02_run_sql.py.

-- name: overall_indicators
SELECT * FROM v_indicators_overall;

-- name: lga_indicators
SELECT * FROM v_lga_indicators ORDER BY state, lga;

-- name: access_by_displacement_and_sex
SELECT displacement_status, sex, COUNT(*) AS beneficiaries,
       ROUND(100.0 * SUM(CASE WHEN psychosocial_support_access = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 1) AS pct_pss_access,
       ROUND(100.0 * SUM(CASE WHEN protection_incident_referral = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 1) AS pct_referred,
       ROUND(AVG(satisfaction_score), 2) AS avg_satisfaction
FROM beneficiaries
GROUP BY displacement_status, sex
ORDER BY displacement_status, sex;

-- name: disability_gap
-- Washington Group style disaggregation: are people with disabilities reached equally?
SELECT disability_status, COUNT(*) AS beneficiaries,
       ROUND(100.0 * SUM(CASE WHEN psychosocial_support_access = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 1) AS pct_pss_access,
       ROUND(100.0 * SUM(CASE WHEN satisfied = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 1) AS pct_satisfied
FROM beneficiaries
GROUP BY disability_status;

-- name: referral_service_mix
SELECT referral_service_type, COUNT(*) AS referrals,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS pct_of_referrals
FROM beneficiaries
WHERE protection_incident_referral = 'Yes'
GROUP BY referral_service_type
ORDER BY referrals DESC;

-- name: satisfaction_distribution
SELECT satisfaction_level, COUNT(*) AS beneficiaries,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS pct
FROM beneficiaries
GROUP BY satisfaction_level
ORDER BY satisfaction_level;

-- name: children_school_attendance
SELECT state, age_group, COUNT(*) AS children,
       SUM(CASE WHEN school_attendance = 'Yes' THEN 1 ELSE 0 END) AS attending,
       ROUND(100.0 * SUM(CASE WHEN school_attendance = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 1) AS pct_attending
FROM beneficiaries
WHERE age_band = 'Child (10-17)'
GROUP BY state, age_group
ORDER BY state, age_group;

-- name: safeguarding_followup
-- Children aged 10-14 recorded in livelihood activities: IDs for the protection team only.
SELECT beneficiary_id, state, lga, sex, age_group, school_attendance
FROM beneficiaries
WHERE flag_child_livelihood = 'Yes'
ORDER BY state, lga;

-- name: low_satisfaction_hotspots
SELECT lga, displacement_status, COUNT(*) AS beneficiaries,
       SUM(CASE WHEN satisfaction_score <= 2 THEN 1 ELSE 0 END) AS dissatisfied,
       ROUND(100.0 * SUM(CASE WHEN satisfaction_score <= 2 THEN 1 ELSE 0 END) / COUNT(*), 1) AS pct_dissatisfied
FROM beneficiaries
GROUP BY lga, displacement_status
HAVING COUNT(*) >= 5
ORDER BY pct_dissatisfied DESC;

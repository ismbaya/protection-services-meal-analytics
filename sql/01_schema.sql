-- 01_schema.sql
-- One row per beneficiary interviewed (clean file from python/01_clean.py).
-- Runs on SQLite and PostgreSQL.

DROP TABLE IF EXISTS beneficiaries;

CREATE TABLE beneficiaries (
    beneficiary_id               VARCHAR(10) PRIMARY KEY,
    state                        VARCHAR(20) NOT NULL,
    lga                          VARCHAR(30) NOT NULL,
    sex                          VARCHAR(10) CHECK (sex IN ('Male', 'Female')),
    age_group                    VARCHAR(10) NOT NULL,
    disability_status            VARCHAR(3)  CHECK (disability_status IN ('Yes', 'No')),
    displacement_status          VARCHAR(20) NOT NULL,
    livelihood_participation     VARCHAR(3),
    school_attendance            VARCHAR(3),
    psychosocial_support_access  VARCHAR(3),
    protection_incident_referral VARCHAR(3),
    referral_service_type        VARCHAR(30),
    satisfaction_score           INTEGER CHECK (satisfaction_score BETWEEN 1 AND 5),
    age_band                     VARCHAR(15),
    flag_child_livelihood        VARCHAR(3),
    satisfied                    VARCHAR(3),
    satisfaction_level           VARCHAR(25),
    age_group_order              INTEGER
);

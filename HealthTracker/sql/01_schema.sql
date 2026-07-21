-- ============================================================
--  HALT LIFESTYLE TRACKER - MySQL Database Schema
--  Author : Raghavendra Nayak
--  © 2025 Raghavendra Nayak. All Rights Reserved.
--  Project : HALT - Health & Life Tracker
--  Version : 1.0
-- ============================================================

CREATE DATABASE IF NOT EXISTS halt_tracker;
USE halt_tracker;

-- ─────────────────────────────────────────────
--  TABLE 1 : daily_log  (main self-tracking)
-- ─────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS daily_log (
    log_id          INT AUTO_INCREMENT PRIMARY KEY,
    log_date        DATE NOT NULL UNIQUE,

    -- SLEEP
    hours_slept     DECIMAL(4,2) DEFAULT 0 COMMENT 'Total sleep in hours',
    sleep_quality   ENUM('Bad','Okay','Good','Great') DEFAULT 'Okay',

    -- STUDY
    hours_studied   DECIMAL(4,2) DEFAULT 0 COMMENT 'Study/learning hours',
    study_topics    VARCHAR(255)  DEFAULT NULL COMMENT 'What was studied',

    -- WORKOUT / EXERCISE
    workout_done    TINYINT(1)   DEFAULT 0 COMMENT '1=Yes 0=No',
    workout_type    VARCHAR(100) DEFAULT NULL COMMENT 'e.g. Gym, Yoga, Running',
    workout_mins    INT          DEFAULT 0   COMMENT 'Duration in minutes',

    -- MEDITATION
    meditated       TINYINT(1)   DEFAULT 0,
    meditation_mins INT          DEFAULT 0,

    -- FOOD & NUTRITION
    meals_eaten     INT          DEFAULT 0,
    healthy_meals   INT          DEFAULT 0 COMMENT 'Count of healthy meals',
    junk_eaten      INT          DEFAULT 0 COMMENT 'Count of junk/unhealthy items',
    water_ml        INT          DEFAULT 0 COMMENT 'Water consumed in mL',

    -- MOOD / ENERGY
    mood_score      TINYINT      DEFAULT 5  COMMENT '1-10 scale',
    energy_level    TINYINT      DEFAULT 5  COMMENT '1-10 scale',

    -- NOTES
    notes           TEXT         DEFAULT NULL,

    created_at      TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at      TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- ─────────────────────────────────────────────
--  TABLE 2 : goals
-- ─────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS goals (
    goal_id         INT AUTO_INCREMENT PRIMARY KEY,
    goal_title      VARCHAR(200) NOT NULL,
    goal_desc       TEXT         DEFAULT NULL,
    category        ENUM('Health','Study','Fitness','Mindfulness','Nutrition','Personal') NOT NULL,
    timeframe       ENUM('15days','30days','3months','6months','12months') NOT NULL,
    target_value    DECIMAL(10,2) DEFAULT NULL COMMENT 'Numeric target if applicable',
    target_unit     VARCHAR(50)   DEFAULT NULL COMMENT 'e.g. hours, kg, days',
    status          ENUM('Not Started','In Progress','Completed','Dropped') DEFAULT 'Not Started',
    start_date      DATE NOT NULL,
    target_date     DATE NOT NULL,
    completed_date  DATE DEFAULT NULL,
    progress_pct    DECIMAL(5,2) DEFAULT 0.00 COMMENT 'Percentage 0-100',
    notes           TEXT DEFAULT NULL,
    created_at      TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at      TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- ─────────────────────────────────────────────
--  TABLE 3 : goal_milestones
-- ─────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS goal_milestones (
    milestone_id    INT AUTO_INCREMENT PRIMARY KEY,
    goal_id         INT NOT NULL,
    milestone_title VARCHAR(200) NOT NULL,
    due_date        DATE NOT NULL,
    is_done         TINYINT(1) DEFAULT 0,
    done_date       DATE DEFAULT NULL,
    FOREIGN KEY (goal_id) REFERENCES goals(goal_id) ON DELETE CASCADE
);

-- ─────────────────────────────────────────────
--  TABLE 4 : weekly_summary (auto-computed)
-- ─────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS weekly_summary (
    week_id         INT AUTO_INCREMENT PRIMARY KEY,
    week_start      DATE NOT NULL,
    week_end        DATE NOT NULL,
    avg_sleep       DECIMAL(4,2),
    total_study_hrs DECIMAL(6,2),
    workout_days    INT,
    meditation_days INT,
    avg_water_ml    INT,
    avg_mood        DECIMAL(4,2),
    avg_energy      DECIMAL(4,2),
    healthy_meals_total INT,
    junk_total      INT,
    created_at      TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ─────────────────────────────────────────────
--  TABLE 5 : habit_streaks
-- ─────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS habit_streaks (
    streak_id       INT AUTO_INCREMENT PRIMARY KEY,
    habit_name      VARCHAR(100) NOT NULL,
    current_streak  INT DEFAULT 0,
    longest_streak  INT DEFAULT 0,
    last_logged     DATE DEFAULT NULL,
    updated_at      TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

INSERT INTO habit_streaks (habit_name) VALUES
('Sleep 7+ Hours'),
('Study 2+ Hours'),
('Workout'),
('Meditate'),
('Drink 2L Water'),
('Eat Healthy');

-- ─────────────────────────────────────────────
--  INDEXES for performance
-- ─────────────────────────────────────────────
CREATE INDEX idx_log_date    ON daily_log(log_date);
CREATE INDEX idx_goal_status ON goals(status);
CREATE INDEX idx_goal_tf     ON goals(timeframe);

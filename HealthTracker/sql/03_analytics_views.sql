-- ============================================================
--  HALT LIFESTYLE TRACKER - Analytics Views & Queries
--  (Designed for Tableau / Excel import)
--  Author : Raghavendra Nayak
--  © 2025 Raghavendra Nayak. All Rights Reserved.
-- ============================================================

USE halt_tracker;

-- ─────────────────────────────────────────────
--  VIEW 1 : vw_daily_health_score
--  Computes a composite daily health score (0-100)
-- ─────────────────────────────────────────────
CREATE OR REPLACE VIEW vw_daily_health_score AS
SELECT
    log_date,
    hours_slept,
    hours_studied,
    workout_done,
    meditated,
    water_ml,
    mood_score,
    energy_level,
    healthy_meals,
    junk_eaten,
    ROUND(
        (LEAST(hours_slept / 8, 1) * 20)  +   -- Sleep       : 20 pts
        (LEAST(hours_studied / 4, 1) * 20) +   -- Study       : 20 pts
        (workout_done * 15)                +   -- Workout     : 15 pts
        (meditated * 10)                   +   -- Meditation  : 10 pts
        (LEAST(water_ml / 2500, 1) * 10)   +   -- Hydration   : 10 pts
        ((mood_score / 10) * 10)           +   -- Mood        : 10 pts
        ((energy_level / 10) * 5)          +   -- Energy      :  5 pts
        (LEAST(healthy_meals / 3, 1) * 7)  +   -- Healthy eat :  7 pts
        (GREATEST(0, (3 - junk_eaten) / 3) * 3) -- No junk    :  3 pts
    , 2) AS health_score_100
FROM daily_log;

-- ─────────────────────────────────────────────
--  VIEW 2 : vw_goal_overview
-- ─────────────────────────────────────────────
CREATE OR REPLACE VIEW vw_goal_overview AS
SELECT
    g.goal_id,
    g.goal_title,
    g.category,
    g.timeframe,
    g.status,
    g.target_value,
    g.target_unit,
    g.progress_pct,
    g.start_date,
    g.target_date,
    g.completed_date,
    DATEDIFF(g.target_date, CURDATE()) AS days_remaining,
    COUNT(m.milestone_id)              AS total_milestones,
    SUM(m.is_done)                     AS milestones_done
FROM goals g
LEFT JOIN goal_milestones m ON g.goal_id = m.goal_id
GROUP BY g.goal_id;

-- ─────────────────────────────────────────────
--  VIEW 3 : vw_monthly_kpis  (for Tableau dashboard)
-- ─────────────────────────────────────────────
CREATE OR REPLACE VIEW vw_monthly_kpis AS
SELECT
    DATE_FORMAT(log_date, '%Y-%m') AS month_year,
    COUNT(*)                        AS days_tracked,
    ROUND(AVG(hours_slept), 2)     AS avg_sleep_hrs,
    ROUND(SUM(hours_studied), 1)   AS total_study_hrs,
    SUM(workout_done)              AS workout_days,
    SUM(meditated)                 AS meditation_days,
    ROUND(AVG(water_ml))           AS avg_water_ml,
    ROUND(AVG(mood_score), 1)      AS avg_mood,
    ROUND(AVG(energy_level), 1)    AS avg_energy,
    SUM(healthy_meals)             AS total_healthy_meals,
    SUM(junk_eaten)                AS total_junk_eaten,
    ROUND(SUM(healthy_meals) / (SUM(healthy_meals) + SUM(junk_eaten)) * 100, 1) AS healthy_meal_pct
FROM daily_log
GROUP BY DATE_FORMAT(log_date, '%Y-%m');

-- ─────────────────────────────────────────────
--  VIEW 4 : vw_streak_analysis
-- ─────────────────────────────────────────────
CREATE OR REPLACE VIEW vw_sleep_streak AS
SELECT
    log_date,
    hours_slept,
    CASE WHEN hours_slept >= 7 THEN 1 ELSE 0 END AS hit_target,
    SUM(CASE WHEN hours_slept >= 7 THEN 1 ELSE 0 END)
        OVER (ORDER BY log_date ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS cumulative_good_days
FROM daily_log;

-- ─────────────────────────────────────────────
--  VIEW 5 : vw_goals_by_timeframe  (summary for charts)
-- ─────────────────────────────────────────────
CREATE OR REPLACE VIEW vw_goals_by_timeframe AS
SELECT
    timeframe,
    status,
    COUNT(*) AS goal_count,
    ROUND(AVG(progress_pct), 1) AS avg_progress
FROM goals
GROUP BY timeframe, status;

-- ─────────────────────────────────────────────
--  STORED PROCEDURE : sp_compute_weekly_summary
-- ─────────────────────────────────────────────
DELIMITER $$
CREATE PROCEDURE IF NOT EXISTS sp_compute_weekly_summary(IN p_week_start DATE)
BEGIN
    DECLARE v_week_end DATE;
    SET v_week_end = DATE_ADD(p_week_start, INTERVAL 6 DAY);

    INSERT INTO weekly_summary
      (week_start, week_end, avg_sleep, total_study_hrs, workout_days,
       meditation_days, avg_water_ml, avg_mood, avg_energy, healthy_meals_total, junk_total)
    SELECT
        p_week_start,
        v_week_end,
        ROUND(AVG(hours_slept),2),
        ROUND(SUM(hours_studied),1),
        SUM(workout_done),
        SUM(meditated),
        ROUND(AVG(water_ml)),
        ROUND(AVG(mood_score),2),
        ROUND(AVG(energy_level),2),
        SUM(healthy_meals),
        SUM(junk_eaten)
    FROM daily_log
    WHERE log_date BETWEEN p_week_start AND v_week_end
    ON DUPLICATE KEY UPDATE
        avg_sleep           = VALUES(avg_sleep),
        total_study_hrs     = VALUES(total_study_hrs),
        workout_days        = VALUES(workout_days),
        meditation_days     = VALUES(meditation_days),
        avg_water_ml        = VALUES(avg_water_ml),
        avg_mood            = VALUES(avg_mood),
        avg_energy          = VALUES(avg_energy),
        healthy_meals_total = VALUES(healthy_meals_total),
        junk_total          = VALUES(junk_total);
END$$
DELIMITER ;

-- ─────────────────────────────────────────────
--  USEFUL REPORTING QUERIES
-- ─────────────────────────────────────────────

-- Q1: Top 5 best health score days
-- SELECT log_date, health_score_100
-- FROM vw_daily_health_score
-- ORDER BY health_score_100 DESC LIMIT 5;

-- Q2: Goals nearing deadline
-- SELECT goal_title, timeframe, progress_pct, days_remaining
-- FROM vw_goal_overview
-- WHERE status != 'Completed'
-- ORDER BY days_remaining ASC LIMIT 10;

-- Q3: Correlation - sleep vs mood
-- SELECT ROUND(hours_slept) AS sleep_bucket, ROUND(AVG(mood_score),1) AS avg_mood
-- FROM daily_log
-- GROUP BY ROUND(hours_slept)
-- ORDER BY sleep_bucket;

-- Q4: Weekly progress trend
-- SELECT week_start, avg_sleep, total_study_hrs, workout_days, avg_mood
-- FROM weekly_summary ORDER BY week_start;

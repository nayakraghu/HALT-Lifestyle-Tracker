-- ============================================================
--  HALT LIFESTYLE TRACKER - Sample / Seed Data
--  Author : Raghavendra Nayak
--  © 2025 Raghavendra Nayak. All Rights Reserved.
-- ============================================================

USE halt_tracker;

-- ─────────────────────────────────────────────
--  30 Days of Daily Log Data (June 2025)
-- ─────────────────────────────────────────────
INSERT INTO daily_log
  (log_date, hours_slept, sleep_quality, hours_studied, study_topics,
   workout_done, workout_type, workout_mins, meditated, meditation_mins,
   meals_eaten, healthy_meals, junk_eaten, water_ml, mood_score, energy_level, notes)
VALUES
('2025-06-01', 7.5, 'Good',  3.0, 'Math, Python',      1, 'Gym',     60, 1, 15, 3, 2, 1, 2500, 8, 7, 'Good start to June!'),
('2025-06-02', 6.0, 'Okay',  2.5, 'Science',            1, 'Running', 30, 1, 10, 3, 2, 1, 2000, 7, 6, NULL),
('2025-06-03', 8.0, 'Great', 4.0, 'History, English',   0, NULL,       0, 1, 20, 3, 3, 0, 3000, 9, 9, 'Super productive day'),
('2025-06-04', 5.5, 'Bad',   1.5, 'Python',             0, NULL,       0, 0,  0, 3, 1, 2, 1500, 4, 4, 'Lazy day ugh'),
('2025-06-05', 7.0, 'Good',  3.0, 'Math',               1, 'Yoga',    45, 1, 15, 3, 2, 1, 2200, 7, 7, NULL),
('2025-06-06', 7.5, 'Good',  3.5, 'Science, Python',    1, 'Gym',     60, 1, 20, 3, 3, 0, 2800, 8, 8, 'No junk today!'),
('2025-06-07', 9.0, 'Great', 2.0, 'English',            1, 'Running', 45, 1, 15, 3, 2, 1, 2500, 8, 8, 'Weekend vibes'),
('2025-06-08', 6.5, 'Okay',  3.0, 'Math, History',      1, 'Gym',     50, 0,  0, 3, 2, 1, 2000, 6, 6, NULL),
('2025-06-09', 7.0, 'Good',  4.0, 'Python Projects',    0, NULL,       0, 1, 10, 3, 2, 1, 2200, 7, 7, 'Coding marathon'),
('2025-06-10', 7.5, 'Good',  3.5, 'Science, Math',      1, 'Yoga',    45, 1, 20, 3, 3, 0, 3000, 9, 8, 'Great mood'),
('2025-06-11', 8.0, 'Great', 2.5, 'English',            1, 'Running', 30, 1, 15, 3, 2, 1, 2500, 8, 7, NULL),
('2025-06-12', 5.0, 'Bad',   1.0, 'Math (distracted)',  0, NULL,       0, 0,  0, 3, 1, 3, 1000, 3, 3, 'Bad day, too many distractions'),
('2025-06-13', 7.0, 'Good',  3.0, 'Python, History',    1, 'Gym',     60, 1, 15, 3, 2, 1, 2200, 7, 7, 'Back on track'),
('2025-06-14', 7.5, 'Good',  3.5, 'Science, English',   1, 'Yoga',    40, 1, 20, 3, 3, 0, 2800, 8, 8, NULL),
('2025-06-15', 8.0, 'Great', 4.0, 'All subjects review',1, 'Running', 45, 1, 15, 3, 3, 0, 3000, 9, 9, 'Mid-month check - doing great!'),
('2025-06-16', 6.0, 'Okay',  2.0, 'Math',               0, NULL,       0, 0,  0, 3, 1, 2, 1800, 5, 5, NULL),
('2025-06-17', 7.0, 'Good',  3.0, 'Python',             1, 'Gym',     55, 1, 10, 3, 2, 1, 2200, 7, 7, NULL),
('2025-06-18', 7.5, 'Good',  3.5, 'History, Science',   1, 'Running', 30, 1, 20, 3, 2, 1, 2500, 8, 7, NULL),
('2025-06-19', 8.0, 'Great', 4.0, 'English, Math',      1, 'Yoga',    45, 1, 15, 3, 3, 0, 3000, 9, 8, 'On fire this week!'),
('2025-06-20', 6.5, 'Okay',  2.5, 'Science',            1, 'Gym',     60, 0,  0, 3, 2, 1, 2000, 6, 6, NULL),
('2025-06-21', 7.0, 'Good',  3.0, 'Python Projects',    1, 'Running', 35, 1, 15, 3, 2, 1, 2200, 7, 7, 'Weekend study session'),
('2025-06-22', 9.0, 'Great', 1.5, 'Light reading',      1, 'Yoga',    60, 1, 20, 3, 3, 0, 3000, 9, 9, 'Rest & recovery day'),
('2025-06-23', 7.5, 'Good',  3.5, 'Math, History',      1, 'Gym',     55, 1, 15, 3, 2, 1, 2500, 8, 8, NULL),
('2025-06-24', 7.0, 'Good',  3.0, 'Science, English',   0, NULL,       0, 1, 10, 3, 2, 1, 2000, 7, 6, 'Skipped workout - tired'),
('2025-06-25', 8.0, 'Great', 4.5, 'Python, Math',       1, 'Running', 40, 1, 20, 3, 3, 0, 3000, 9, 9, 'BEST study day of the month!'),
('2025-06-26', 6.0, 'Okay',  2.0, 'History',            1, 'Gym',     60, 0,  0, 3, 1, 2, 1800, 5, 5, NULL),
('2025-06-27', 7.5, 'Good',  3.0, 'Science, Python',    1, 'Yoga',    45, 1, 15, 3, 2, 1, 2500, 7, 7, NULL),
('2025-06-28', 8.0, 'Great', 3.5, 'All subjects',       1, 'Running', 45, 1, 20, 3, 3, 0, 2800, 8, 8, 'Almost end of month!'),
('2025-06-29', 7.0, 'Good',  4.0, 'Math, English',      1, 'Gym',     60, 1, 15, 3, 2, 1, 2500, 8, 7, NULL),
('2025-06-30', 8.5, 'Great', 4.0, 'Month review',       1, 'Yoga',    45, 1, 20, 3, 3, 0, 3000, 9, 9, 'Month ended amazingly! Proud of myself');

-- ─────────────────────────────────────────────
--  GOALS (15d, 30d, 3m, 6m, 12m)
-- ─────────────────────────────────────────────
INSERT INTO goals (goal_title, goal_desc, category, timeframe, target_value, target_unit, status, start_date, target_date, progress_pct) VALUES
-- 15-day goals
('Sleep 7+ Hours Every Day for 15 Days',      'Build a consistent sleep habit',                 'Health',       '15days',   15,    'days',   'Completed',   '2025-06-01', '2025-06-15', 100.00),
('No Junk Food for 15 Days',                  'Cut out chips, soda, fried stuff completely',    'Nutrition',    '15days',   15,    'days',   'Completed',   '2025-06-01', '2025-06-15', 100.00),
('Study at least 2 hours daily (15 days)',    'Build study discipline',                         'Study',        '15days',   30,    'hours',  'Completed',   '2025-06-01', '2025-06-15', 100.00),
('Meditate 10 mins every day for 15 days',   'Start a mindfulness habit',                      'Mindfulness',  '15days',   150,   'mins',   'Completed',   '2025-06-01', '2025-06-15', 100.00),

-- 30-day goals
('Run 50km total in June',                    'Build cardio endurance',                         'Fitness',      '30days',   50,    'km',     'In Progress', '2025-06-01', '2025-06-30', 72.00),
('Drink 2.5L water daily for 30 days',       'Stay hydrated every single day',                 'Health',       '30days',   75,    'litres', 'In Progress', '2025-06-01', '2025-06-30', 80.00),
('Complete Python Basics Course',             'Finish all 30 modules on Coursera',              'Study',        '30days',   30,    'modules','In Progress', '2025-06-01', '2025-06-30', 65.00),
('Workout 25 days out of 30',                'Maintain workout consistency',                    'Fitness',      '30days',   25,    'days',   'In Progress', '2025-06-01', '2025-06-30', 88.00),

-- 3-month goals
('Lose 3kg body weight',                     'Through diet + consistent exercise',              'Fitness',      '3months',  3,     'kg',     'In Progress', '2025-06-01', '2025-08-31', 33.00),
('Read 6 Books (2 per month)',               'Self-improvement and knowledge building',         'Personal',     '3months',  6,     'books',  'In Progress', '2025-06-01', '2025-08-31', 16.00),
('Achieve 90% in Next School Exam',         'Focus and study hard for exams',                  'Study',        '3months',  90,    '%',      'Not Started', '2025-06-01', '2025-08-31', 0.00),
('Build Personal Portfolio Website',        'Using HTML CSS JavaScript',                        'Study',        '3months',  1,     'website','In Progress', '2025-06-01', '2025-08-31', 20.00),

-- 6-month goals
('Learn Data Analysis with Python',         'Pandas, NumPy, Matplotlib, Tableau',              'Study',        '6months',  1,     'course', 'In Progress', '2025-06-01', '2025-11-30', 10.00),
('Save Rs 5000 from pocket money',          'Spend wisely, save consistently',                 'Personal',     '6months',  5000,  'rupees', 'In Progress', '2025-06-01', '2025-11-30', 15.00),
('Run a 5km without stopping',              'Build stamina over 6 months',                     'Fitness',      '6months',  5,     'km',     'In Progress', '2025-06-01', '2025-11-30', 30.00),
('Master Excel & Tableau Basics',           'For data analytics projects',                     'Study',        '6months',  1,     'skill',  'In Progress', '2025-06-01', '2025-11-30', 25.00),

-- 12-month goals
('Get Selected in School Science Olympiad', 'Train and prepare for Olympiad 2026',             'Study',        '12months', 1,     'selection','Not Started','2025-06-01','2026-05-31', 0.00),
('Learn to Cook 10 Healthy Meals',          'Be independent, eat healthy',                     'Nutrition',    '12months', 10,    'recipes','In Progress', '2025-06-01', '2026-05-31', 20.00),
('Zero Junk Food Days > 300/365',           'Make healthy eating a lifestyle',                 'Nutrition',    '12months', 300,   'days',   'In Progress', '2025-06-01', '2026-05-31', 17.00),
('Build a Full Data Analytics Project',     'End-to-end project with SQL + Python + Tableau', 'Study',        '12months', 1,     'project','In Progress', '2025-06-01', '2026-05-31', 5.00);

-- ─────────────────────────────────────────────
--  GOAL MILESTONES
-- ─────────────────────────────────────────────
INSERT INTO goal_milestones (goal_id, milestone_title, due_date, is_done, done_date) VALUES
(5,  'Run 12km in first 10 days',          '2025-06-10', 1, '2025-06-10'),
(5,  'Hit 25km by mid-month',              '2025-06-15', 1, '2025-06-15'),
(5,  'Reach 40km by June 25',             '2025-06-25', 1, '2025-06-24'),
(7,  'Finish Python Module 1-10',          '2025-06-10', 1, '2025-06-09'),
(7,  'Finish Python Module 11-20',         '2025-06-20', 1, '2025-06-19'),
(9,  'Lose first 1kg',                     '2025-07-15', 0, NULL),
(11, 'Practice Problems Set 1',            '2025-07-01', 0, NULL),
(12, 'HTML/CSS basics done',               '2025-07-15', 0, NULL);

-- ─────────────────────────────────────────────
--  WEEKLY SUMMARIES (auto computed values)
-- ─────────────────────────────────────────────
INSERT INTO weekly_summary
  (week_start, week_end, avg_sleep, total_study_hrs, workout_days, meditation_days, avg_water_ml, avg_mood, avg_energy, healthy_meals_total, junk_total)
VALUES
('2025-06-01', '2025-06-07', 7.36, 19.5, 5, 6, 2357, 7.57, 7.28, 15, 4),
('2025-06-08', '2025-06-14', 7.07, 22.0, 5, 5, 2386, 7.00, 6.71, 15, 5),
('2025-06-15', '2025-06-21', 7.21, 21.5, 6, 5, 2457, 7.43, 7.28, 15, 5),
('2025-06-22', '2025-06-28', 7.57, 23.0, 6, 6, 2629, 7.86, 7.57, 16, 4);

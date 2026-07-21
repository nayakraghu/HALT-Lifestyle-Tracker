# 📊 Tableau Dashboard Guide — HALT Lifestyle Tracker
**Author:** Raghavendra Nayak  
**© 2025 Raghavendra Nayak. All Rights Reserved.**

---

## 🔌 How to Connect Tableau to Your Data

### Option A — Connect via MySQL
1. Open Tableau Desktop
2. Click **Connect → To a Server → MySQL**
3. Server: `localhost` | Port: `3306`
4. Database: `halt_tracker`
5. Username / Password: your MySQL credentials
6. Click **Sign In**
7. You'll see all tables and views available

**Recommended Views to Import:**
| View | Use For |
|------|---------|
| `vw_daily_health_score` | Main trend dashboard |
| `vw_goal_overview` | Goal tracker viz |
| `vw_monthly_kpis` | Monthly KPI cards |
| `vw_goals_by_timeframe` | Pie / bar chart of goals |

---

### Option B — Connect via Excel
1. Open Tableau Desktop
2. Click **Connect → To a File → Microsoft Excel**
3. Select `HALT_Lifestyle_Tracker_Raghavendra_Nayak.xlsx`
4. Use the **📤 Tableau Export** sheet as your data source
5. Click **Sheet 1** to start building

---

## 📈 Recommended Dashboards to Build

### Dashboard 1: Daily Health Overview
- **Sheet 1:** Line chart — Health Score over time (Date on X, Score on Y)
- **Sheet 2:** Bar chart — Sleep Hours by Date (color by Sleep Quality)
- **Sheet 3:** KPI text tiles — Avg Sleep, Study Hours, Workout Days
- **Filters:** Date range filter, Sleep Quality filter

### Dashboard 2: Goal Tracker
- **Sheet 4:** Horizontal bar chart — Progress % by Goal Title
- **Sheet 5:** Treemap — Goals by Category
- **Sheet 6:** Pie chart — Goals by Status (Completed / In Progress / Not Started)
- **Color:** Green=Completed, Orange=In Progress, Red=Not Started

### Dashboard 3: Nutrition & Fitness
- **Sheet 7:** Stacked bar — Healthy Meals vs Junk per Day
- **Sheet 8:** Dual axis — Water (mL) vs Mood Score
- **Sheet 9:** Scatter plot — Sleep vs Energy Level

### Dashboard 4: Weekly Summary
- **Sheet 10:** Heat map — Mood Score by Day of Week
- **Sheet 11:** Line chart — Weekly Study Hours trend

---

## 🎨 Colour Palette (Use these exact colours for consistency)
| Element | Hex Code |
|---------|----------|
| Primary / Navy | `#1A1A2E` |
| Accent / Red-Pink | `#E94560` |
| Success / Green | `#27AE60` |
| Warning / Orange | `#F39C12` |
| Info / Teal | `#16A085` |
| Meditation / Purple | `#8E44AD` |
| Background | `#F8F9FA` |

---

## 💡 Calculated Fields to Create in Tableau

```
// Health Score (if not using the SQL view)
Health Score = 
  MIN([Hours Slept]/8, 1)*20 +
  MIN([Hours Studied]/4, 1)*20 +
  [Workout Done]*15 +
  [Meditated]*10 +
  MIN([Water Ml]/2500, 1)*10 +
  ([Mood Score]/10)*10 +
  ([Energy Level]/10)*5 +
  MIN([Healthy Meals]/3, 1)*7 +
  MAX(0, (3-[Junk Eaten])/3)*3

// Healthy Meal Percentage
Healthy Meal % = [Healthy Meals] / ([Healthy Meals] + [Junk Eaten]) * 100

// Water Goal Met?
Water Goal = IF [Water Ml] >= 2500 THEN "✅ Met" ELSE "❌ Not Met" END
```

---

## 📤 Exporting for Sharing
- File → Export → Packaged Workbook (.twbx) — includes data
- Publish to Tableau Public (free) to share online
- Dashboard → Export as Image / PDF for submission

---

*Made with 💚 by Raghavendra Nayak | Student Data Analytics Project*

"""
HALT Lifestyle Tracker - Excel Workbook Builder
Author : Raghavendra Nayak
© 2025 Raghavendra Nayak. All Rights Reserved.
"""

from openpyxl import Workbook
from openpyxl.styles import (
    Font, PatternFill, Alignment, Border, Side,
    GradientFill
)
from openpyxl.utils import get_column_letter
from openpyxl.chart import BarChart, LineChart, PieChart, Reference
from openpyxl.chart.series import DataPoint
from openpyxl.formatting.rule import ColorScaleRule, DataBarRule
import datetime

wb = Workbook()

# ── colour palette ──────────────────────────────────────────────
C_DEEP    = "1A1A2E"   # navy background header
C_ACCENT  = "E94560"   # red-pink accent
C_LIME    = "0F3460"   # dark blue secondary
C_GOLD    = "FFD700"   # goal gold
C_GREEN   = "27AE60"   # success green
C_RED     = "E74C3C"   # danger red
C_ORANGE  = "F39C12"   # warning orange
C_PURPLE  = "8E44AD"   # meditation purple
C_TEAL    = "16A085"   # water teal
C_GRAY    = "BDC3C7"   # light gray
C_WHITE   = "FFFFFF"
C_OFFWH   = "F8F9FA"
C_YELLOW  = "FFFDE7"   # light yellow bg

def fill(hex_color):
    return PatternFill("solid", fgColor=hex_color)

def font(bold=False, color=C_DEEP, size=11, italic=False):
    return Font(bold=bold, color=color, size=size, italic=italic, name="Calibri")

def border_all():
    thin = Side(style="thin", color="CCCCCC")
    return Border(left=thin, right=thin, top=thin, bottom=thin)

def border_thick():
    thick = Side(style="medium", color="888888")
    return Border(left=thick, right=thick, top=thick, bottom=thick)

def center():
    return Alignment(horizontal="center", vertical="center", wrap_text=True)

def left():
    return Alignment(horizontal="left", vertical="center", wrap_text=True)

def style_header(cell, text, bg=C_DEEP, fg=C_WHITE, sz=12, bold=True):
    cell.value = text
    cell.font = Font(bold=bold, color=fg, size=sz, name="Calibri")
    cell.fill = fill(bg)
    cell.alignment = center()
    cell.border = border_all()

def style_subheader(cell, text, bg=C_LIME, fg=C_WHITE, sz=11):
    cell.value = text
    cell.font = Font(bold=True, color=fg, size=sz, name="Calibri")
    cell.fill = fill(bg)
    cell.alignment = center()
    cell.border = border_all()

def style_cell(cell, value=None, bg=C_WHITE, fg=C_DEEP, bold=False, align="center"):
    if value is not None:
        cell.value = value
    cell.font = Font(bold=bold, color=fg, size=10, name="Calibri")
    cell.fill = fill(bg)
    cell.alignment = Alignment(horizontal=align, vertical="center", wrap_text=True)
    cell.border = border_all()

# ══════════════════════════════════════════════════════════════════════
# SHEET 1 : DASHBOARD (Cover)
# ══════════════════════════════════════════════════════════════════════
ws_dash = wb.active
ws_dash.title = "🏠 Dashboard"
ws_dash.sheet_view.showGridLines = False

# set column widths
for col, w in [(1,3),(2,20),(3,18),(4,18),(5,18),(6,18),(7,18),(8,18),(9,3)]:
    ws_dash.column_dimensions[get_column_letter(col)].width = w
for r in range(1,50):
    ws_dash.row_dimensions[r].height = 20

# Title banner
ws_dash.merge_cells("B1:H1")
ws_dash.merge_cells("B2:H2")
ws_dash.merge_cells("B3:H3")
ws_dash.merge_cells("B4:H4")
ws_dash.merge_cells("B5:H5")

style_header(ws_dash["B1"], "🌟 HALT - Health & Life Tracker 🌟", bg=C_DEEP, sz=18)
style_header(ws_dash["B2"], "Holistic Daily Self-Tracking for a Better You", bg=C_ACCENT, sz=13)
style_header(ws_dash["B3"], "Author: Raghavendra Nayak  |  © 2025 All Rights Reserved", bg=C_LIME, sz=10)
style_header(ws_dash["B4"], "Version 1.0  |  Start Date: June 2025", bg=C_LIME, sz=10)
ws_dash["B5"].value = ""
ws_dash["B5"].fill = fill(C_OFFWH)

# KPI Cards row headers
kpi_headers = ["😴 Avg Sleep", "📚 Study Hrs\n(Month)", "💪 Workout\nDays", "🧘 Meditate\nDays", "💧 Avg Water\n(mL)", "😊 Avg Mood"]
kpi_values  = ["=AVERAGE('📅 Daily Log'!C3:C32)", "=SUM('📅 Daily Log'!E3:E32)",
               "=COUNTIF('📅 Daily Log'!G3:G32,1)", "=COUNTIF('📅 Daily Log'!J3:J32,1)",
               "=AVERAGE('📅 Daily Log'!N3:N32)", "=AVERAGE('📅 Daily Log'!O3:O32)"]
kpi_cols = [2,3,4,5,6,7]
kpi_colors= [C_LIME, "16537E", C_GREEN, C_PURPLE, C_TEAL, C_ACCENT]

ws_dash.merge_cells("B6:H6")
style_header(ws_dash["B6"], "📊  MONTHLY KPI SUMMARY", bg=C_DEEP, sz=12)

for i, (hdr, val, col, clr) in enumerate(zip(kpi_headers, kpi_values, kpi_cols, kpi_colors)):
    ws_dash.row_dimensions[7].height = 30
    ws_dash.row_dimensions[8].height = 35
    c_hdr = ws_dash.cell(row=7, column=col)
    c_val = ws_dash.cell(row=8, column=col)
    style_header(c_hdr, hdr, bg=clr, sz=10)
    c_val.value = val
    c_val.font = Font(bold=True, color=C_WHITE, size=14, name="Calibri")
    c_val.fill = fill(clr)
    c_val.alignment = center()
    c_val.border = border_all()
    if col == 5:  # water
        c_val.number_format = "#,##0"
    elif col in [2, 7]:
        c_val.number_format = "0.0"
    elif col == 3:
        c_val.number_format = "0.0"

# Spacer
ws_dash.merge_cells("B9:H9")
ws_dash["B9"].fill = fill(C_OFFWH)

# Goal summary section
ws_dash.merge_cells("B10:H10")
style_header(ws_dash["B10"], "🎯  GOALS AT A GLANCE", bg=C_GOLD, fg=C_DEEP, sz=12)

goal_labels = [
    ("15-Day Goals",  "=COUNTIFS('🎯 Goals'!D3:D22,\"15days\",'🎯 Goals'!F3:F22,\"Completed\")",
                      "=COUNTIF('🎯 Goals'!D3:D22,\"15days\")"),
    ("30-Day Goals",  "=COUNTIFS('🎯 Goals'!D3:D22,\"30days\",'🎯 Goals'!F3:F22,\"Completed\")",
                      "=COUNTIF('🎯 Goals'!D3:D22,\"30days\")"),
    ("3-Month Goals", "=COUNTIFS('🎯 Goals'!D3:D22,\"3months\",'🎯 Goals'!F3:F22,\"Completed\")",
                      "=COUNTIF('🎯 Goals'!D3:D22,\"3months\")"),
    ("6-Month Goals", "=COUNTIFS('🎯 Goals'!D3:D22,\"6months\",'🎯 Goals'!F3:F22,\"Completed\")",
                      "=COUNTIF('🎯 Goals'!D3:D22,\"6months\")"),
    ("12-Month Goals","=COUNTIFS('🎯 Goals'!D3:D22,\"12months\",'🎯 Goals'!F3:F22,\"Completed\")",
                      "=COUNTIF('🎯 Goals'!D3:D22,\"12months\")"),
]

ws_dash.row_dimensions[11].height = 22
ws_dash.row_dimensions[12].height = 24
for col_i, (label, done_f, total_f) in enumerate(goal_labels):
    c1 = ws_dash.cell(row=11, column=col_i+2)
    c2 = ws_dash.cell(row=12, column=col_i+2)
    style_subheader(c1, label, bg="2C3E50", sz=9)
    c2.value = done_f + "&\"/\"&" + total_f[1:]
    c2.font = Font(bold=True, color=C_WHITE, size=12, name="Calibri")
    c2.fill = fill(C_GREEN)
    c2.alignment = center()
    c2.border = border_all()

# Navigation section
ws_dash.merge_cells("B14:H14")
style_header(ws_dash["B14"], "📂  NAVIGATE THE WORKBOOK", bg=C_DEEP, sz=12)

nav_items = [
    ("📅 Daily Log",    "Log your daily habits every day",          "B"),
    ("🎯 Goals",        "Track your 15d / 30d / 3m / 6m / 1yr goals", "C"),
    ("📊 Weekly Report","Auto-calculated weekly performance",         "D"),
    ("🍎 Nutrition",    "Food, water, healthy vs junk tracking",     "E"),
    ("💪 Fitness",      "Workout & meditation tracker",              "F"),
    ("📈 Charts",       "Visualize your progress trends",            "G"),
]
for r_i, (name, desc, _) in enumerate(nav_items):
    r = 15 + r_i
    ws_dash.row_dimensions[r].height = 22
    c1 = ws_dash.cell(row=r, column=2); style_cell(c1, name,  bg=C_ACCENT, fg=C_WHITE, bold=True)
    c2 = ws_dash.cell(row=r, column=3)
    ws_dash.merge_cells(f"C{r}:H{r}")
    style_cell(c2, desc, bg=C_OFFWH, fg=C_DEEP, align="left")

ws_dash.merge_cells("B22:H22")
style_header(ws_dash["B22"], "💡 TIP: Fill in the Daily Log sheet every day for best results!", bg=C_ORANGE, fg=C_DEEP, sz=11)

ws_dash.merge_cells("B23:H23")
ws_dash["B23"].value = "Made with 💚 by Raghavendra Nayak | Student Data Analytics Project | © 2025 All Rights Reserved"
ws_dash["B23"].font = Font(italic=True, color="888888", size=9, name="Calibri")
ws_dash["B23"].alignment = center()

# ══════════════════════════════════════════════════════════════════════
# SHEET 2 : DAILY LOG
# ══════════════════════════════════════════════════════════════════════
ws_log = wb.create_sheet("📅 Daily Log")
ws_log.sheet_view.showGridLines = False

log_cols = [
    ("A","#",4), ("B","Date",13), ("C","Hours\nSlept",10), ("D","Sleep\nQuality",12),
    ("E","Hours\nStudied",10), ("F","Study Topics",22), ("G","Workout\n(1/0)",10),
    ("H","Workout\nType",14), ("I","Workout\nMins",10), ("J","Meditated\n(1/0)",10),
    ("K","Meditate\nMins",10), ("L","Meals\nEaten",8), ("M","Healthy\nMeals",10),
    ("N","Junk\nEaten",8), ("O","Water\n(mL)",10), ("P","Mood\n(1-10)",9),
    ("Q","Energy\n(1-10)",9), ("R","Health\nScore",10), ("S","Notes",30)
]
for col_letter, label, width in log_cols:
    ws_log.column_dimensions[col_letter].width = width
    c = ws_log.cell(row=1, column=ord(col_letter)-64)
    style_header(c, label, bg=C_DEEP, sz=9)

ws_log.row_dimensions[1].height = 35

# Sample data (30 rows = June 2025)
sample_data = [
    (1,"2025-06-01",7.5,"Good",3.0,"Math, Python",1,"Gym",60,1,15,3,2,1,2500,8,7,"Good start!"),
    (2,"2025-06-02",6.0,"Okay",2.5,"Science",1,"Running",30,1,10,3,2,1,2000,7,6,""),
    (3,"2025-06-03",8.0,"Great",4.0,"History, English",0,"",0,1,20,3,3,0,3000,9,9,"Super productive"),
    (4,"2025-06-04",5.5,"Bad",1.5,"Python",0,"",0,0,0,3,1,2,1500,4,4,"Lazy day ugh"),
    (5,"2025-06-05",7.0,"Good",3.0,"Math",1,"Yoga",45,1,15,3,2,1,2200,7,7,""),
    (6,"2025-06-06",7.5,"Good",3.5,"Science, Python",1,"Gym",60,1,20,3,3,0,2800,8,8,"No junk today!"),
    (7,"2025-06-07",9.0,"Great",2.0,"English",1,"Running",45,1,15,3,2,1,2500,8,8,"Weekend vibes"),
    (8,"2025-06-08",6.5,"Okay",3.0,"Math, History",1,"Gym",50,0,0,3,2,1,2000,6,6,""),
    (9,"2025-06-09",7.0,"Good",4.0,"Python Projects",0,"",0,1,10,3,2,1,2200,7,7,"Coding marathon"),
    (10,"2025-06-10",7.5,"Good",3.5,"Science, Math",1,"Yoga",45,1,20,3,3,0,3000,9,8,"Great mood"),
    (11,"2025-06-11",8.0,"Great",2.5,"English",1,"Running",30,1,15,3,2,1,2500,8,7,""),
    (12,"2025-06-12",5.0,"Bad",1.0,"Math (distracted)",0,"",0,0,0,3,1,3,1000,3,3,"Bad day!!"),
    (13,"2025-06-13",7.0,"Good",3.0,"Python, History",1,"Gym",60,1,15,3,2,1,2200,7,7,"Back on track"),
    (14,"2025-06-14",7.5,"Good",3.5,"Science, English",1,"Yoga",40,1,20,3,3,0,2800,8,8,""),
    (15,"2025-06-15",8.0,"Great",4.0,"All subjects",1,"Running",45,1,15,3,3,0,3000,9,9,"Mid-month check!"),
    (16,"2025-06-16",6.0,"Okay",2.0,"Math",0,"",0,0,0,3,1,2,1800,5,5,""),
    (17,"2025-06-17",7.0,"Good",3.0,"Python",1,"Gym",55,1,10,3,2,1,2200,7,7,""),
    (18,"2025-06-18",7.5,"Good",3.5,"History, Science",1,"Running",30,1,20,3,2,1,2500,8,7,""),
    (19,"2025-06-19",8.0,"Great",4.0,"English, Math",1,"Yoga",45,1,15,3,3,0,3000,9,8,"On fire!"),
    (20,"2025-06-20",6.5,"Okay",2.5,"Science",1,"Gym",60,0,0,3,2,1,2000,6,6,""),
    (21,"2025-06-21",7.0,"Good",3.0,"Python Projects",1,"Running",35,1,15,3,2,1,2200,7,7,"Weekend study"),
    (22,"2025-06-22",9.0,"Great",1.5,"Light reading",1,"Yoga",60,1,20,3,3,0,3000,9,9,"Rest & recovery"),
    (23,"2025-06-23",7.5,"Good",3.5,"Math, History",1,"Gym",55,1,15,3,2,1,2500,8,8,""),
    (24,"2025-06-24",7.0,"Good",3.0,"Science, English",0,"",0,1,10,3,2,1,2000,7,6,"Skipped workout"),
    (25,"2025-06-25",8.0,"Great",4.5,"Python, Math",1,"Running",40,1,20,3,3,0,3000,9,9,"BEST study day!"),
    (26,"2025-06-26",6.0,"Okay",2.0,"History",1,"Gym",60,0,0,3,1,2,1800,5,5,""),
    (27,"2025-06-27",7.5,"Good",3.0,"Science, Python",1,"Yoga",45,1,15,3,2,1,2500,7,7,""),
    (28,"2025-06-28",8.0,"Great",3.5,"All subjects",1,"Running",45,1,20,3,3,0,2800,8,8,"Almost done!"),
    (29,"2025-06-29",7.0,"Good",4.0,"Math, English",1,"Gym",60,1,15,3,2,1,2500,8,7,""),
    (30,"2025-06-30",8.5,"Great",4.0,"Month review",1,"Yoga",45,1,20,3,3,0,3000,9,9,"Month ended amazingly!"),
]

row_colors = [C_WHITE, C_OFFWH]
for i, row_data in enumerate(sample_data):
    r = i + 2
    ws_log.row_dimensions[r].height = 18
    bg = row_colors[i % 2]
    for col_i, val in enumerate(row_data, start=1):
        c = ws_log.cell(row=r, column=col_i)
        style_cell(c, val, bg=bg)
    # Health score formula in column R (18)
    ws_log.cell(row=r, column=18).value = (
        f"=ROUND(MIN(C{r}/8,1)*20 + MIN(E{r}/4,1)*20 + G{r}*15 + J{r}*10 + "
        f"MIN(O{r}/2500,1)*10 + (P{r}/10)*10 + (Q{r}/10)*5 + "
        f"MIN(M{r}/3,1)*7 + MAX(0,(3-N{r})/3)*3, 1)"
    )
    ws_log.cell(row=r, column=18).number_format = "0.0"

# Color scale on health score column
ws_log.conditional_formatting.add(
    f"R2:R31",
    ColorScaleRule(
        start_type="min", start_color=C_RED,
        mid_type="percentile", mid_value=50, mid_color=C_ORANGE,
        end_type="max", end_color=C_GREEN
    )
)
# Data bars on sleep
ws_log.conditional_formatting.add(
    "C2:C31",
    DataBarRule(start_type="min", end_type="max", color="2196F3")
)

# Totals row
tot_r = 32
ws_log.row_dimensions[tot_r].height = 20
style_subheader(ws_log.cell(row=tot_r, column=1), "TOTALS/AVG", bg=C_DEEP)
ws_log.merge_cells(f"A{tot_r}:B{tot_r}")
for col, formula in [
    (3,f"=ROUND(AVERAGE(C2:C31),1)"), (5,f"=ROUND(SUM(E2:E31),1)"),
    (7,f"=SUM(G2:G31)"), (9,f"=SUM(I2:I31)"),
    (10,f"=SUM(J2:J31)"), (13,f"=SUM(M2:M31)"),
    (14,f"=SUM(N2:N31)"), (15,f"=ROUND(AVERAGE(O2:O31))"),
    (16,f"=ROUND(AVERAGE(P2:P31),1)"), (17,f"=ROUND(AVERAGE(Q2:Q31),1)"),
    (18,f"=ROUND(AVERAGE(R2:R31),1)")
]:
    c = ws_log.cell(row=tot_r, column=col)
    c.value = formula
    c.font = Font(bold=True, color=C_WHITE, size=10, name="Calibri")
    c.fill = fill(C_DEEP)
    c.alignment = center()
    c.border = border_all()

# ══════════════════════════════════════════════════════════════════════
# SHEET 3 : GOALS
# ══════════════════════════════════════════════════════════════════════
ws_goals = wb.create_sheet("🎯 Goals")
ws_goals.sheet_view.showGridLines = False

goal_col_defs = [
    ("A","#",4),("B","Goal Title",35),("C","Category",14),("D","Timeframe",12),
    ("E","Target\nValue",10),("F","Status",13),("G","Start Date",12),
    ("H","Target Date",12),("I","Progress %",11),("J","Days\nLeft",9),("K","Notes",30)
]
for col_l, label, width in goal_col_defs:
    ws_goals.column_dimensions[col_l].width = width
    c = ws_goals.cell(row=1, column=ord(col_l)-64)
    style_header(c, label, bg=C_DEEP)

ws_goals.row_dimensions[1].height = 32

goals_data = [
    # 15-day
    (1,"Sleep 7+ Hours Every Day for 15 Days","Health","15days","15 days","Completed","2025-06-01","2025-06-15",100,"Done!"),
    (2,"No Junk Food for 15 Days","Nutrition","15days","15 days","Completed","2025-06-01","2025-06-15",100,"So proud!"),
    (3,"Study at least 2 hrs daily (15 days)","Study","15days","30 hours","Completed","2025-06-01","2025-06-15",100,"Built the habit"),
    (4,"Meditate 10 mins/day for 15 days","Mindfulness","15days","150 mins","Completed","2025-06-01","2025-06-15",100,"Feel calmer"),
    # 30-day
    (5,"Run 50km total in June","Fitness","30days","50 km","In Progress","2025-06-01","2025-06-30",72,"Almost there!"),
    (6,"Drink 2.5L water daily for 30 days","Health","30days","75 litres","In Progress","2025-06-01","2025-06-30",80,""),
    (7,"Complete Python Basics Course","Study","30days","30 modules","In Progress","2025-06-01","2025-06-30",65,""),
    (8,"Workout 25 days out of 30","Fitness","30days","25 days","In Progress","2025-06-01","2025-06-30",88,""),
    # 3-month
    (9,"Lose 3kg body weight","Fitness","3months","3 kg","In Progress","2025-06-01","2025-08-31",33,""),
    (10,"Read 6 Books (2 per month)","Personal","3months","6 books","In Progress","2025-06-01","2025-08-31",16,""),
    (11,"Achieve 90% in Next School Exam","Study","3months","90%","Not Started","2025-06-01","2025-08-31",0,"Need to start prep"),
    (12,"Build Personal Portfolio Website","Study","3months","1 website","In Progress","2025-06-01","2025-08-31",20,""),
    # 6-month
    (13,"Learn Data Analysis with Python","Study","6months","1 course","In Progress","2025-06-01","2025-11-30",10,""),
    (14,"Save Rs 5000 from pocket money","Personal","6months","Rs 5000","In Progress","2025-06-01","2025-11-30",15,""),
    (15,"Run a 5km without stopping","Fitness","6months","5 km","In Progress","2025-06-01","2025-11-30",30,""),
    (16,"Master Excel & Tableau Basics","Study","6months","1 skill","In Progress","2025-06-01","2025-11-30",25,""),
    # 12-month
    (17,"Get Selected in Science Olympiad","Study","12months","1 selection","Not Started","2025-06-01","2026-05-31",0,"Big dream!"),
    (18,"Learn to Cook 10 Healthy Meals","Nutrition","12months","10 recipes","In Progress","2025-06-01","2026-05-31",20,""),
    (19,"Zero Junk Food Days > 300/365","Nutrition","12months","300 days","In Progress","2025-06-01","2026-05-31",17,""),
    (20,"Build a Full Data Analytics Project","Study","12months","1 project","In Progress","2025-06-01","2026-05-31",5,"This project!"),
]

status_colors = {
    "Completed":   C_GREEN,
    "In Progress": C_ORANGE,
    "Not Started": C_RED,
    "Dropped":     "888888"
}
tf_colors = {
    "15days":   "E8F5E9",
    "30days":   "E3F2FD",
    "3months":  "FFF3E0",
    "6months":  "F3E5F5",
    "12months": "FBE9E7"
}

for i, row in enumerate(goals_data):
    r = i + 2
    ws_goals.row_dimensions[r].height = 22
    bg = tf_colors.get(row[3], C_WHITE)
    for col_i, val in enumerate(row, start=1):
        c = ws_goals.cell(row=r, column=col_i)
        style_cell(c, val, bg=bg)
    # Days left formula
    ws_goals.cell(row=r, column=10).value = f'=MAX(0,DATEDIF(TODAY(),H{r},"D"))'
    # Status badge color
    status = row[5]
    sc = ws_goals.cell(row=r, column=6)
    sc.font = Font(bold=True, color=C_WHITE, size=10, name="Calibri")
    sc.fill = fill(status_colors.get(status, C_GRAY))
    # Progress bar (data bar) color scale
ws_goals.conditional_formatting.add(
    "I2:I21",
    ColorScaleRule(
        start_type="num", start_value=0, start_color=C_RED,
        mid_type="num", mid_value=50, mid_color=C_ORANGE,
        end_type="num", end_value=100, end_color=C_GREEN
    )
)

# Section headers between goal groups
section_rows = {6:"── 30-Day Goals ──", 10:"── 3-Month Goals ──", 14:"── 6-Month Goals ──", 18:"── 12-Month Goals ──"}
# (We already put data in those rows; section labels are in the Timeframe column)

# Summary stats rows below
sum_r = 23
ws_goals.merge_cells(f"A{sum_r}:K{sum_r}")
style_header(ws_goals[f"A{sum_r}"], "📊  GOAL SUMMARY", bg=C_DEEP)

labels_s = ["Completed Goals","In Progress","Not Started","Overall Avg Progress"]
formulas_s = [
    '=COUNTIF(F2:F21,"Completed")',
    '=COUNTIF(F2:F21,"In Progress")',
    '=COUNTIF(F2:F21,"Not Started")',
    '=ROUND(AVERAGE(I2:I21),1)&"%"'
]
for col_i, (lbl, frm) in enumerate(zip(labels_s, formulas_s)):
    c1 = ws_goals.cell(row=24, column=col_i*2+1)
    c2 = ws_goals.cell(row=25, column=col_i*2+1)
    style_subheader(c1, lbl, bg="2C3E50")
    c2.value = frm
    c2.font = Font(bold=True, color=C_WHITE, size=13, name="Calibri")
    c2.fill = fill([C_GREEN, C_ORANGE, C_RED, C_TEAL][col_i])
    c2.alignment = center()
    c2.border = border_all()
    ws_goals.row_dimensions[25].height = 28

# ══════════════════════════════════════════════════════════════════════
# SHEET 4 : WEEKLY REPORT
# ══════════════════════════════════════════════════════════════════════
ws_week = wb.create_sheet("📊 Weekly Report")
ws_week.sheet_view.showGridLines = False

week_cols = [
    ("A","Week",10),("B","Dates",22),("C","Avg Sleep",10),("D","Study Hrs",10),
    ("E","Workout Days",12),("F","Meditate Days",13),("G","Avg Water (mL)",13),
    ("H","Avg Mood",10),("I","Avg Energy",10),("J","Healthy Meals",12),
    ("K","Junk Eaten",10),("L","Health Score",12)
]
for col_l, label, width in week_cols:
    ws_week.column_dimensions[col_l].width = width
    c = ws_week.cell(row=1, column=ord(col_l)-64)
    style_header(c, label, bg=C_DEEP)
ws_week.row_dimensions[1].height = 30

weekly_data = [
    ("W1","Jun 01-07",7.4,19.5,5,6,2357,7.6,7.3,15,4),
    ("W2","Jun 08-14",7.1,22.0,5,5,2386,7.0,6.7,15,5),
    ("W3","Jun 15-21",7.2,21.5,6,5,2457,7.4,7.3,15,5),
    ("W4","Jun 22-28",7.6,23.0,6,6,2629,7.9,7.6,16,4),
]
for i, wd in enumerate(weekly_data):
    r = i + 2
    ws_week.row_dimensions[r].height = 20
    bg = [C_WHITE, C_OFFWH][i % 2]
    for col_i, val in enumerate(wd, start=1):
        style_cell(ws_week.cell(row=r, column=col_i), val, bg=bg)
    # Health score column L
    r_c = ws_week.cell(row=r, column=12)
    r_c.value = f"=ROUND(MIN(C{r}/8,1)*20+MIN(D{r}/40,1)*20+(E{r}/7)*15+(F{r}/7)*10+MIN(G{r}/2500,1)*10+(H{r}/10)*10+(I{r}/10)*5+MIN(J{r}/21,1)*7+MAX(0,(21-K{r})/21)*3,1)"
    style_cell(r_c, bg=bg)
    r_c.number_format = "0.0"

# Best/Worst week highlights
ws_week.merge_cells("A7:L7")
ws_week["A7"].value = "💡  Weekly Insights"
ws_week["A7"].font = Font(bold=True, color=C_WHITE, size=11, name="Calibri")
ws_week["A7"].fill = fill(C_LIME)
ws_week["A7"].alignment = center()
ws_week.row_dimensions[7].height = 22

insights = [
    ("Best Sleep Week:", "=INDEX(B2:B5,MATCH(MAX(C2:C5),C2:C5,0))"),
    ("Most Study Hours:", "=INDEX(B2:B5,MATCH(MAX(D2:D5),D2:D5,0))"),
    ("Most Workout Days:", "=INDEX(B2:B5,MATCH(MAX(E2:E5),E2:E5,0))"),
    ("Best Mood Week:", "=INDEX(B2:B5,MATCH(MAX(H2:H5),H2:H5,0))"),
]
for r_i, (lbl, frm) in enumerate(insights):
    r = 8 + r_i
    ws_week.row_dimensions[r].height = 20
    style_subheader(ws_week.cell(row=r, column=1), lbl, bg="2C3E50", sz=9)
    c2 = ws_week.cell(row=r, column=2); c2.value = frm
    c2.font = Font(bold=True, color=C_GREEN, size=11, name="Calibri")
    c2.fill = fill(C_OFFWH); c2.alignment = left(); c2.border = border_all()

ws_week.conditional_formatting.add("L2:L5", ColorScaleRule(start_type="min",start_color=C_RED,end_type="max",end_color=C_GREEN))

# ══════════════════════════════════════════════════════════════════════
# SHEET 5 : NUTRITION
# ══════════════════════════════════════════════════════════════════════
ws_nut = wb.create_sheet("🍎 Nutrition")
ws_nut.sheet_view.showGridLines = False

nut_cols = [
    ("A","Date",12),("B","Meals Eaten",12),("C","Healthy Meals",13),
    ("D","Junk Eaten",11),("E","Water (mL)",11),("F","Healthy %",11),
    ("G","Water Goal Met?\n(2500mL)",13),("H","Rating",10)
]
for col_l, label, width in nut_cols:
    ws_nut.column_dimensions[col_l].width = width
    c = ws_nut.cell(row=1, column=ord(col_l)-64)
    style_header(c, label, bg=C_TEAL)
ws_nut.row_dimensions[1].height = 35

for i, row in enumerate(sample_data):
    r = i + 2
    ws_nut.row_dimensions[r].height = 18
    bg = [C_WHITE, C_OFFWH][i % 2]
    date_v, meals, healthy, junk, water = row[1], row[11], row[12], row[13], row[14]
    style_cell(ws_nut.cell(row=r, column=1), date_v, bg=bg)
    style_cell(ws_nut.cell(row=r, column=2), meals, bg=bg)
    style_cell(ws_nut.cell(row=r, column=3), healthy, bg=bg)
    style_cell(ws_nut.cell(row=r, column=4), junk, bg=bg)
    style_cell(ws_nut.cell(row=r, column=5), water, bg=bg)
    # Healthy % formula
    f_c = ws_nut.cell(row=r, column=6)
    f_c.value = f"=IFERROR(ROUND(C{r}/(C{r}+D{r})*100,1),0)"
    f_c.number_format = "0.0\"%\""
    style_cell(f_c, bg=bg)
    # Goal met
    g_c = ws_nut.cell(row=r, column=7)
    g_c.value = f'=IF(E{r}>=2500,"✅ YES","❌ NO")'
    style_cell(g_c, bg=bg)
    # Rating
    rat_c = ws_nut.cell(row=r, column=8)
    rat_c.value = f'=IF(F{r}>=80,"🌟 Excellent",IF(F{r}>=60,"👍 Good",IF(F{r}>=40,"😐 Okay","❌ Poor")))'
    style_cell(rat_c, bg=bg)

ws_nut.conditional_formatting.add("F2:F31", ColorScaleRule(start_type="num",start_value=0,start_color=C_RED,end_type="num",end_value=100,end_color=C_GREEN))

# ══════════════════════════════════════════════════════════════════════
# SHEET 6 : FITNESS
# ══════════════════════════════════════════════════════════════════════
ws_fit = wb.create_sheet("💪 Fitness")
ws_fit.sheet_view.showGridLines = False

fit_cols = [
    ("A","Date",12),("B","Workout Done?",14),("C","Type",14),("D","Mins",10),
    ("E","Sleep Hrs",10),("F","Sleep Quality",13),("G","Meditated?",13),
    ("H","Meditation Mins",15),("I","Mood",9),("J","Energy",9),("K","Recovery Score",14)
]
for col_l, label, width in fit_cols:
    ws_fit.column_dimensions[col_l].width = width
    c = ws_fit.cell(row=1, column=ord(col_l)-64)
    style_header(c, label, bg=C_GREEN)
ws_fit.row_dimensions[1].height = 30

for i, row in enumerate(sample_data):
    r = i + 2
    ws_fit.row_dimensions[r].height = 18
    bg = [C_WHITE, C_OFFWH][i % 2]
    vals = [row[1], "✅ YES" if row[6]==1 else "❌ NO", row[7], row[8],
            row[2], row[3], "✅ YES" if row[9]==1 else "❌ NO", row[10], row[15], row[16]]
    for col_i, val in enumerate(vals, start=1):
        style_cell(ws_fit.cell(row=r, column=col_i), val, bg=bg)
    # Recovery score
    rec = ws_fit.cell(row=r, column=11)
    rec.value = f"=ROUND((MIN(E{r}/8,1)*40)+(I{r}/10*30)+(IF(G{r}=\"✅ YES\",1,0)*20)+(MIN(H{r}/20,1)*10),1)"
    style_cell(rec, bg=bg)

ws_fit.conditional_formatting.add("K2:K31", ColorScaleRule(start_type="min",start_color=C_RED,end_type="max",end_color=C_GREEN))

# ══════════════════════════════════════════════════════════════════════
# SHEET 7 : CHARTS (data for Tableau export too)
# ══════════════════════════════════════════════════════════════════════
ws_chart = wb.create_sheet("📈 Charts")
ws_chart.sheet_view.showGridLines = False

# Pull data for charts
ws_chart.merge_cells("A1:H1")
style_header(ws_chart["A1"], "📈 PROGRESS CHARTS - HALT Lifestyle Tracker", bg=C_DEEP, sz=13)
ws_chart.row_dimensions[1].height = 28

# Chart 1: Health Score Over Time
chart1 = LineChart()
chart1.title = "Daily Health Score (June 2025)"
chart1.style = 10
chart1.y_axis.title = "Score (0-100)"
chart1.x_axis.title = "Day"
chart1.height = 12
chart1.width = 22

# Add data ref from daily log sheet
from openpyxl.utils import quote_sheetname
data_ref = Reference(ws_log, min_col=18, min_row=1, max_row=31)
chart1.add_data(data_ref, titles_from_data=True)
chart1.series[0].graphicalProperties.line.solidFill = C_ACCENT
chart1.series[0].graphicalProperties.line.width = 20000
ws_chart.add_chart(chart1, "A3")

# Chart 2: Sleep vs Mood Bar Chart
chart2 = BarChart()
chart2.type = "col"
chart2.title = "Sleep Hours vs Mood Score"
chart2.y_axis.title = "Value"
chart2.height = 12
chart2.width = 22
sleep_ref = Reference(ws_log, min_col=3, min_row=1, max_row=31)
mood_ref  = Reference(ws_log, min_col=16, min_row=1, max_row=31)
chart2.add_data(sleep_ref, titles_from_data=True)
chart2.add_data(mood_ref, titles_from_data=True)
chart2.series[0].graphicalProperties.solidFill = "2196F3"
chart2.series[1].graphicalProperties.solidFill = C_ACCENT
ws_chart.add_chart(chart2, "A24")

# Chart 3: Workout + Meditation pie (in weekly summary)
# Pie: Workout vs Rest days
chart3 = PieChart()
chart3.title = "Workout Days vs Rest Days (June)"
chart3.height = 12
chart3.width = 14
pie_labels = ["A","B"]

# Create mini data for pie chart
for row_i, (lbl, val) in enumerate([("Workout Days","=COUNTIF('📅 Daily Log'!G2:G31,1)"),
                                     ("Rest Days","=COUNTIF('📅 Daily Log'!G2:G31,0)")]):
    ws_chart.cell(row=45, column=row_i+1).value = lbl
    ws_chart.cell(row=46, column=row_i+1).value = val

pie_data_ref   = Reference(ws_chart, min_col=1, max_col=2, min_row=46)
pie_labels_ref = Reference(ws_chart, min_col=1, max_col=2, min_row=45)
chart3.add_data(pie_data_ref)
chart3.set_categories(pie_labels_ref)
ws_chart.add_chart(chart3, "K3")

# ══════════════════════════════════════════════════════════════════════
# SHEET 8 : TABLEAU EXPORT DATA
# ══════════════════════════════════════════════════════════════════════
ws_tab = wb.create_sheet("📤 Tableau Export")
ws_tab.sheet_view.showGridLines = False

tab_headers = [
    "Date","Hrs Slept","Sleep Quality","Hrs Studied","Workout Done",
    "Workout Type","Workout Mins","Meditated","Meditate Mins",
    "Total Meals","Healthy Meals","Junk Eaten","Water mL",
    "Mood Score","Energy Level","Health Score",
    "Healthy Meal %","Water Goal Met","Notes"
]
for col_i, hdr in enumerate(tab_headers, start=1):
    c = ws_tab.cell(row=1, column=col_i)
    style_header(c, hdr, bg=C_PURPLE, sz=10)
    ws_tab.column_dimensions[get_column_letter(col_i)].width = 14

for i, row in enumerate(sample_data):
    r = i + 2
    ws_tab.row_dimensions[r].height = 18
    bg = [C_WHITE, C_OFFWH][i % 2]
    vals_out = [
        row[1], row[2], row[3], row[4],
        "Yes" if row[6]==1 else "No",
        row[7], row[8],
        "Yes" if row[9]==1 else "No",
        row[10], row[11], row[12], row[13], row[14],
        row[15], row[16]
    ]
    for col_i, val in enumerate(vals_out, start=1):
        style_cell(ws_tab.cell(row=r, column=col_i), val, bg=bg)

    # Computed cols
    hs = ws_tab.cell(row=r, column=16)
    hs.value = f"='📅 Daily Log'!R{r}"
    style_cell(hs, bg=bg)

    hmp = ws_tab.cell(row=r, column=17)
    hmp.value = f"=IFERROR(ROUND(L{r}/(L{r}+M{r})*100,1),0)"
    style_cell(hmp, bg=bg)

    wgm = ws_tab.cell(row=r, column=18)
    wgm.value = f'=IF(M{r}>=2500,"Yes","No")'
    style_cell(wgm, bg=bg)

    note_c = ws_tab.cell(row=r, column=19)
    style_cell(note_c, row[17], bg=bg, align="left")

ws_tab.merge_cells("A33:S33")
ws_tab["A33"].value = "ℹ️  Connect this sheet to Tableau / Power BI as your data source. Refresh after adding new daily log entries."
ws_tab["A33"].font = Font(italic=True, color="666666", size=9, name="Calibri")
ws_tab["A33"].alignment = left()

# ══════════════════════════════════════════════════════════════════════
# REORDER SHEETS
# ══════════════════════════════════════════════════════════════════════
wb.move_sheet("🏠 Dashboard", offset=0)

# ── Save ──────────────────────────────────────────────────────────────
out_path = "/home/claude/HealthTracker/excel/HALT_Lifestyle_Tracker_Raghavendra_Nayak.xlsx"
wb.save(out_path)
print(f"✅ Excel workbook saved: {out_path}")

# Student Performance Analysis

> **Codomax Internship — Week 1 Task**

A Python script that analyzes student scores using **NumPy**, **Pandas**, and **Matplotlib**. It generates a sample dataset, handles missing values using mean imputation, computes totals, averages, grades, pass/fail status, summary statistics, and exports both a cleaned CSV and a 3-panel visualization chart.

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-2.x-013243?logo=numpy&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-3.x-150458?logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.x-11557C)
![Internship](https://img.shields.io/badge/Codomax-Week%201%20Task-4F46E5)

---

## Output Chart

![Student Performance Charts](student_charts.png)

---

## Program Output

```text
Created sample file: students.csv

--- Raw Data ---
     Name  Study_Hours  Math  Science  English
0   Aarav           15  88.0     85.0     82.0
1  Bhavna           11  76.0     80.0     77.0
2  Chirag            8  64.0     68.0     71.0
3    Diya            4  45.0     50.0     58.0
4   Eshan           17  92.0     90.0     85.0

--- Missing Values ---
Name           0
Study_Hours    0
Math           1
Science        1
English        1
dtype: int64
Filled missing values in Math with 72.9
Filled missing values in Science with 73.5
Filled missing values in English with 74.4

--- Student Results ---
      Name  Total  Average Grade Result
0    Aarav  255.0    85.00     B   Pass
1   Bhavna  233.0    77.67     C   Pass
2   Chirag  203.0    67.67     D   Pass
3     Diya  153.0    51.00     F   Fail
4    Eshan  267.0    89.00     B   Pass
5    Farah  253.0    84.33     B   Pass
6   Gaurav  192.9    64.30     D   Pass
7     Hina  222.4    74.13     C   Pass
8   Ishaan  216.5    72.17     C   Pass
9     Jiya  136.0    45.33     F   Fail
10   Kabir  277.0    92.33     A   Pass
11   Meera  241.0    80.33     B   Pass

--- Summary Findings ---
Total Students : 12
Class Average  : 73.6
Pass / Fail    : 10 Passed, 2 Failed (83.3% pass rate)
Top Performer  : Kabir (92.33%)
Lowest Score   : Jiya (45.33%)

Subject Averages:
Math       72.91
Science    73.54
English    74.37
dtype: float64

Study Hours vs Average Score Correlation: 0.97

Saved results to students_analyzed.csv
```

---

## Summary Findings

| Metric | Value |
| :--- | :--- |
| **Total Students** | 12 |
| **Class Average** | 73.6% |
| **Pass / Fail** | 10 Passed, 2 Failed (83.3% pass rate) |
| **Top Performer** | Kabir (92.33%) |
| **Lowest Score** | Jiya (45.33%) |
| **Subject Averages** | Math: 72.91 · Science: 73.54 · English: 74.37 |
| **Study Hours vs. Average Correlation** | 0.97 |

---

## Files

```text
codomax-week1-student-performance-analysis/
├── student_analysis.py       # Main analysis script
├── students.csv              # Sample input data
├── students_analyzed.csv     # Output table with totals, averages, grades & results
├── student_charts.png        # Generated Matplotlib chart (3 subplots)
├── requirements.txt          # Python dependencies
├── .gitignore
└── README.md
```

---

## How to Run

```bash
git clone https://github.com/AkashV31/codomax-week1-student-performance-analysis.git
cd codomax-week1-student-performance-analysis
pip install -r requirements.txt
python student_analysis.py
```

---

## Author

**Akash Vishwakarma** ([@AkashV31](https://github.com/AkashV31))  
**Codomax Internship — Week 1 Task**

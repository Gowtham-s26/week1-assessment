# Week 1 Assessment — Python & Data Engineering

## Setup Steps
1. Clone the repository and activate `.venv` (`python -m venv .venv` then `.venv\Scripts\Activate.ps1`).
2. Install dependencies via `pip install -r requirements.txt` and add `API_KEY` to `.env`.
3. Run `python src/task1_core_oop.py`, `python src/task2_files_api.py`, and `notebooks/week1_analysis.ipynb`.

## Summary of Findings
1. Out of 8 employees, 5 earn above 50,000 INR and 4 are based in Chennai.
2. IT has the largest headcount (3 employees), while Finance holds the highest average salary (90,000 INR).
3. Median salary imputation and duplicate removal cleanly restored dataset integrity without distorting averages.
4. An outer join with `departments.csv` revealed that the Operations department currently has 0 assigned employees.
5. External JSONPlaceholder API checks and error handling verified resilient timeout and 404 status handling.

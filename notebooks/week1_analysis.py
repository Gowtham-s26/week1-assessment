#!/usr/bin/env python
# coding: utf-8

# # Week 1 Assessment — NumPy, Pandas & Matplotlib Analysis
# ## 1. NumPy Array Operations & `%timeit` Benchmark

# In[6]:


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

get_ipython().run_line_magic('timeit', '[x * 1.1 for x in range(10000)]')

# 4 students x 3 subjects marks array
marks = np.array([
    [78, 85, 90],
    [65, 70, 72],
    [92, 88, 95],
    [80, 76, 84]
])

print("Shape:", marks.shape)
print("Student averages (axis=1):", np.round(marks.mean(axis=1), 2))
print("Subject averages (axis=0):", np.round(marks.mean(axis=0), 2))

# Add 5 grace marks via broadcasting (capped at 100)
grace_marks = np.minimum(marks + 5, 100)
print("Marks after +5 grace:\n", grace_marks)

# Weighted scores with np.dot
weights = np.array([0.3, 0.3, 0.4])
weighted_scores = np.dot(grace_marks, weights)
print("Weighted scores:", np.round(weighted_scores, 2))


# ## 2. Pandas Inspection, Cleaning, Groupby & Merges

# In[7]:


df_base = pd.read_csv("../data/employees.csv")
df_base.info()
display(df_base.describe())

print("loc row 0 name & salary:", df_base.loc[0, ["name", "salary"]].to_dict())
print("iloc first 2 rows, first 3 cols:\n", df_base.iloc[:2, :3])
print("Filtered IT employees:\n", df_base[df_base["department"] == "IT"])

# Create departments.csv (4 active departments + 1 department with no employees)
departments_df = pd.DataFrame({
    "department": ["Sales", "HR", "IT", "Finance", "Operations"],
    "head": ["Arun", "Priya", "Rahul", "Karthik", "Vikram"],
    "budget": [500000, 350000, 900000, 700000, 400000]
})
departments_df.to_csv("../data/departments.csv", index=False)

# Introduce 2 missing salaries and 1 duplicate row, then clean
messy_df = df_base.copy()
messy_df.loc[1, "salary"] = np.nan
messy_df.loc[5, "salary"] = np.nan
messy_df = pd.concat([messy_df, messy_df.iloc[[0]]], ignore_index=True)

clean_df = messy_df.drop_duplicates().copy()
clean_df["salary"] = clean_df["salary"].fillna(clean_df["salary"].median()).astype(int)
clean_df["department"] = clean_df["department"].astype("category")
clean_df["city"] = clean_df["city"].astype("category")

dept_agg = clean_df.groupby("department", observed=False).agg(
    headcount=("id", "count"),
    avg_salary=("salary", "mean"),
    max_salary=("salary", "max")
).reset_index()
display(dept_agg)

inner_merge = pd.merge(clean_df, departments_df, on="department", how="inner")
left_merge = pd.merge(clean_df, departments_df, on="department", how="left")
outer_merge = pd.merge(clean_df, departments_df, on="department", how="outer")

no_emp_depts = outer_merge.loc[outer_merge["id"].isna(), "department"].tolist()
print("Department(s) with no employees (outer join):", no_emp_depts)


# ## 3. Visualisations (4 Charts Saved to `reports/`)

# In[8]:


fig, ax = plt.subplots(figsize=(7, 4))
ax.bar(dept_agg["department"], dept_agg["avg_salary"], color="#1F4E78", label="Avg Salary (INR)")
ax.set_title("Average Salary by Department")
ax.set_xlabel("Department")
ax.set_ylabel("Average Salary (INR)")
ax.legend()
plt.tight_layout()
plt.savefig("../reports/01_bar_avg_salary.png", dpi=200)
plt.show()


# **Insight:** Finance has the highest average salary (90,000 INR) while Sales has the lowest average salary (41,000 INR).

# In[9]:


fig, ax = plt.subplots(figsize=(7, 4))
ax.hist(clean_df["salary"], bins=5, color="#2E8B57", edgecolor="white", label="Employees")
ax.axvline(clean_df["salary"].median(), color="#D95F02", linestyle="--", label=f"Median: {clean_df['salary'].median():,.0f}")
ax.set_title("Employee Salary Distribution")
ax.set_xlabel("Monthly Salary (INR)")
ax.set_ylabel("Count")
ax.legend()
plt.tight_layout()
plt.savefig("../reports/02_hist_salary.png", dpi=200)
plt.show()


# **Insight:** Most salaries fall between 45,000 and 68,000 INR, with a median of 56,000 INR after cleaning.

# In[10]:


fig, ax = plt.subplots(figsize=(7, 4))
ax.scatter(clean_df["id"], clean_df["salary"], color="#D95F02", s=60, label="Salary")
ax.set_title("Employee ID vs. Monthly Salary")
ax.set_xlabel("Employee ID")
ax.set_ylabel("Monthly Salary (INR)")
ax.legend()
plt.tight_layout()
plt.savefig("../reports/03_scatter_id_salary.png", dpi=200)
plt.show()


# **Insight:** Salary does not increase linearly with ID, peaking at ID 5 (Karthik in Finance at 90,000 INR).

# In[11]:


sorted_salaries = clean_df.sort_values("salary").reset_index(drop=True)
fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(sorted_salaries["name"], sorted_salaries["salary"], marker="o", color="#1F4E78", label="Sorted Salary")
ax.set_title("Sorted Employee Salary Progression")
ax.set_xlabel("Employee (Sorted Lowest to Highest)")
ax.set_ylabel("Monthly Salary (INR)")
ax.legend()
plt.tight_layout()
plt.savefig("../reports/04_line_sorted_salary.png", dpi=200)
plt.show()


# **Insight:** Salaries climb steadily from 30,000 INR (Arun) to 90,000 INR (Karthik), representing a 3x spread.

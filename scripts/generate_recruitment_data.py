import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

random.seed(42)
np.random.seed(42)

n = 400

first_names = ["Emma", "Liam", "Olivia", "Noah", "Ava", "Sophia", "James", "Mia", "Lucas", "Amelia",
               "Ethan", "Isabella", "Mason", "Charlotte", "Logan", "Harper", "Elijah", "Evelyn"]
last_names = ["Smith", "Johnson", "Brown", "Taylor", "Anderson", "Thomas", "Jackson", "White", "Harris", "Martin"]

role_titles = ["Data Analyst", "Recruiter", "HR Analyst", "Talent Coordinator", "Business Analyst",
               "Operations Analyst", "Workforce Analyst", "Recruiting Specialist"]

departments = ["Recruiting", "HR", "Operations", "People Analytics"]
locations = ["Chicago", "Dallas", "Atlanta", "Phoenix", "Miami", "Denver", "Seattle", "Boston"]
regions = {
    "Chicago": "Midwest",
    "Dallas": "South",
    "Atlanta": "South",
    "Phoenix": "West",
    "Miami": "South",
    "Denver": "West",
    "Seattle": "West",
    "Boston": "Northeast"
}

recruiters = ["Sarah Lee", "John Patel", "Maria Gomez", "Kevin Chen", "Ashley Brown", "David Kim"]
sources = ["LinkedIn", "Indeed", "Referral", "Career Fair", "Company Website", "Agency"]
statuses = ["Applied", "Interviewed", "Offered", "Hired", "Rejected"]
education_levels = ["Bachelor's", "Master's", "Associate", "Bootcamp"]
demographic_groups = ["Group A", "Group B", "Group C", "Group D"]
age_groups = ["20-29", "30-39", "40-49", "50+"]

start_date = datetime(2024, 1, 1)

rows = []

for i in range(1, n + 1):
    first = random.choice(first_names)
    last = random.choice(last_names)
    name = f"{first} {last}"
    role = random.choice(role_titles)
    department = random.choice(departments)
    location = random.choice(locations)
    region = regions[location]
    recruiter = random.choice(recruiters)
    source = random.choice(sources)
    status = random.choices(statuses, weights=[20, 20, 15, 25, 20], k=1)[0]
    education = random.choice(education_levels)
    demographic = random.choice(demographic_groups)
    age_group = random.choice(age_groups)
    years_experience = random.randint(0, 12)
    expected_salary = random.randint(50000, 110000)

    application_date = start_date + timedelta(days=random.randint(0, 365))
    interview_date = application_date + timedelta(days=random.randint(3, 20)) if status in ["Interviewed", "Offered", "Hired", "Rejected"] else pd.NaT
    offer_date = interview_date + timedelta(days=random.randint(2, 10)) if status in ["Offered", "Hired"] and pd.notna(interview_date) else pd.NaT
    hire_date = offer_date + timedelta(days=random.randint(2, 14)) if status == "Hired" and pd.notna(offer_date) else pd.NaT
    offered_salary = expected_salary + random.randint(-5000, 8000) if pd.notna(offer_date) else np.nan

    rows.append({
        "candidate_id": f"C{i:04d}",
        "candidate_name": name,
        "role_title": role,
        "department": department,
        "location": location,
        "region": region,
        "recruiter": recruiter,
        "application_date": application_date,
        "interview_date": interview_date,
        "offer_date": offer_date,
        "hire_date": hire_date,
        "status": status,
        "source": source,
        "years_experience": years_experience,
        "education_level": education,
        "expected_salary": expected_salary,
        "offered_salary": offered_salary,
        "demographic_group": demographic,
        "age_group": age_group
    })

df = pd.DataFrame(rows)

# Inject messy issues
df.loc[np.random.choice(df.index, 20, replace=False), "recruiter"] = None
df.loc[np.random.choice(df.index, 15, replace=False), "location"] = " chicago "
df.loc[np.random.choice(df.index, 15, replace=False), "location"] = "CHICAGO"
df.loc[np.random.choice(df.index, 10, replace=False), "role_title"] = "data analyst"
df.loc[np.random.choice(df.index, 10, replace=False), "role_title"] = "Data analyst "
df.loc[np.random.choice(df.index, 8, replace=False), "expected_salary"] = -1000
df.loc[np.random.choice(df.index, 8, replace=False), "candidate_name"] = None

# Add duplicates
duplicate_rows = df.sample(20, random_state=42)
df = pd.concat([df, duplicate_rows], ignore_index=True)

# Shuffle rows
df = df.sample(frac=1, random_state=42).reset_index(drop=True)

# Save files
df.to_csv("data/raw/recruitment_raw.csv", index=False)
df.to_excel("data/raw/recruitment_raw.xlsx", index=False)

print("Raw recruitment dataset created successfully.")
print(df.head())
print(f"Shape: {df.shape}")
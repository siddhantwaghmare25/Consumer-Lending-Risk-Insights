
import pandas as pd
import numpy as np

# Load original datasets
applicants = pd.read_csv(
    '/content/credit_risk_applicants.csv',
    low_memory=False
)

previous_loans = pd.read_csv(
    '/content/credit_risk_previous_loans.csv',
    low_memory=False
)

# Create cleaned copies
applicants_clean = applicants.copy()
previous_loans_clean = previous_loans.copy()

# Replace special employment-day value with NaN
applicants_clean['DAYS_EMPLOYED'] = (
    applicants_clean['DAYS_EMPLOYED'].replace(365243, np.nan)
)

# Replace special date values with NaN
date_columns = [
    'DAYS_FIRST_DRAWING',
    'DAYS_FIRST_DUE',
    'DAYS_LAST_DUE',
    'DAYS_TERMINATION'
]

for column in date_columns:
    previous_loans_clean[column] = (
        previous_loans_clean[column].replace(365243, np.nan)
    )

# Drop columns with extremely high missingness
columns_to_drop = [
    'RATE_INTEREST_PRIMARY',
    'RATE_INTEREST_PRIVILEGED'
]

previous_loans_clean.drop(
    columns=columns_to_drop,
    inplace=True,
    errors='ignore'
)

# Save cleaned datasets
applicants_clean.to_csv('/content/applicants_clean.csv', index=False)
previous_loans_clean.to_csv('/content/previous_loans_clean.csv', index=False)

print("Data cleaning completed successfully.")

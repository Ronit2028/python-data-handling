# ## TL-CLN-201: Missing Value Audit & Imputation
# **Story Points:** 2 | **Timebox:** 15 mins | **File:** `starter_cleaning.py`

# Implement `count_missing(records)` and `impute_missing_numeric(values, strategy="median")` + `impute_missing_category(values, constant=None)`:
# - Treat `None`, `""`, and `"N/A"` (case-insensitive) as missing.
# - Numeric imputation supports `"mean"` and `"median"`.
# - Categorical imputation uses `constant` if provided, otherwise the most frequent value (mode).

# **Acceptance Criteria:**
# - Detects missing counts in `messy_housing_deals.csv` (`city`: 1, `condition`: 1, `area_sqft`: 1, `bedrooms`: 1).
# - Median imputation returns `1320.0` for `[1000, 1320, 9999, None]`.
import pandas as pd 
data = pd.read_csv("D:/Python Data Handling TL/python-data-handling/02-data-cleaning/data/messy_housing_deals.csv")

print(data)
print(data.value_counts())
print(data.isna().sum())
print(data.duplicated().sum())

data['area_sqft'] = data['area_sqft'].fillna(data["area_sqft"].median())
data['bedrooms'] = data['bedrooms'].fillna(data['bedrooms'].median())
data['city'] = data['city'].fillna(data['city'].mode[0])
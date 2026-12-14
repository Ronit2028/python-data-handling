# ## TL-CLN-202: Deduplication & String-to-Number Normalization
# **Story Points:** 3 | **Timebox:** 20 mins | **File:** `starter_cleaning.py`

# Implement `deduplicate_rows(records)`, `clean_category(text)`, and `parse_messy_number(text)`:
# - `deduplicate_rows` removes exact duplicate rows while preserving original order.
# - `clean_category` strips whitespace and converts to Title Case (`" mumbai "` -> `"Mumbai"`).
# - `parse_messy_number` converts `"$1,200"`, `"1,450"`, and `"980 sqft"` into floats (`1200.0`, `1450.0`, `980.0`), returning `None` for `"N/A"` or `""`.

# **Acceptance Criteria:**
# - `messy_housing_deals.csv` shrinks from 22 rows to 20 unique rows.
# - All currency/unit strings parse cleanly to `float`.


import pandas as pd
data = pd.read_csv("D:/Python Data Handling TL/python-data-handling/02-data-cleaning/data/messy_housing_deals.csv")
print(data)

for col in ['city','condition']:
    data[col] = data[col].astype('string').str.strip().str.title()
    
# Convert "1,450", "980 sqft" -> float
data['area_sqft'] = (
    data['area_sqft']
    .astype('string')
    .str.replace(',','',regex=False)
    .str.replace('sqft','',regex=False)
    .str.strip()
)
data['area_sqft'] = pd.to_numeric(data['area_sqft'])
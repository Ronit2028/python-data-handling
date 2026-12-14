# ## TL-CLN-203: IQR Outlier Detection & Regression Slope Impact
# **Story Points:** 5 | **Timebox:** 25 mins | **File:** `starter_cleaning.py`

# Implement `iqr_outliers(values)` and `ols_slope(x, y)`:
# - Compute `Q1`, `Q3`, `IQR`, `lower_fence = Q1 - 1.5 * IQR`, `upper_fence = Q3 + 1.5 * IQR`, and return flagged outliers.
# - Compute OLS slope `sum((x - mx)*(y - my)) / sum((x - mx)**2)` to observe how a single outlier (`price_lakhs = 999.0`) tilts the regression line!

# **Acceptance Criteria:**
# - Flags `999.0` as an upper outlier in `messy_housing_deals.csv`.
# - Demonstrates that removing the `999.0` outlier changes the `area_sqft -> price_lakhs` slope significantly.

import pandas as pd
import numpy as np
data = pd.read_csv("D:/Python Data Handling TL/python-data-handling/02-data-cleaning/data/messy_housing_deals.csv")
print(data)
q1 = data['price_lakhs'].quantile(0.25)
q3 = data['price_lakhs'].quantile(0.75)
iqr = q3 - q1

upper_fence = q3 + 1.5 * iqr
print(f'\nPrice Q1 = {q1:.2f}, Q3 = {q3:.2f}, IQR={iqr:.2f}, Upper Fence={upper_fence:.2f}')
print('Flagged price outliers : \n', data[data['price_lakhs']> upper_fence][['deal_id','city','area_sqft','price_lakhs']])

# compare OLS scope
slope_with_outliers = np.polyfit(data['area_sqft'],data['price_lakhs'],1)[0]
clean_data = data[data['price_lakhs']<= upper_fence]
slope_clean = np.polyfit(clean_data['area_sqft'],clean_data['price_lakhs'],1)[0]

print(f'\nRegression slope with 999.0 outlier : {slope_with_outliers:.4f} lakhs.sqft')
print(f'Regression slope Without 999.0 outliers: {slope_clean:.4f} lakhs/sqft')
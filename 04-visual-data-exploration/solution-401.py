# ## TL-VIZ-401: Histogram Binning & Skew Diagnostic
# **Story Points:** 2 | **Timebox:** 15 mins | **File:** `starter_viz.py`

# Implement `histogram_bins(values, num_bins=6)`:
# - Return `num_bins` equal-width `(low, high, count)` tuples covering `min(values)..max(values)`.
# - Verify total bin counts equal `len(values)`.


import pandas as pd
import matplotlib.pyplot as plt
data = pd.read_csv("D:/Python Data Handling TL/python-data-handling/04-visual-data-exploration/data/student_performance_viz.csv")
print(data)

def histogram_bins(values:list[float],num_bins:int=6):
    if not values or num_bins <= 0:
        raise ValueError('Invalid Input')
    lo,hi = min(values),max(values)
    width = (hi - lo) / num_bins if hi > lo else 1.0
    counts = [0] * num_bins
    for v in values:
        idx = int((v - lo)/ width)
        idx = min(max(idx,0),num_bins - 1)  
         
        counts [idx]+=1
        
    return [(round(lo + i  * width, 2), round(lo + (i+1) * width, 2), counts[i]) for i in range(num_bins)]
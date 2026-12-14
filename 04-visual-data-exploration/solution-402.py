# TL-VIZ-402: Bar Chart Frequency Prep & Grouped Box Summary
# Story Points: 3 | Timebox: 20 mins | File: starter_viz.py

# Implement bar_chart_counts(records, cat_col) and grouped_boxplot_stats(records, cat_col, num_col):

# For each category (e.g. track), compute min, q1, median, q3, max of num_col (exam_score).

import pandas as pd
import matplotlib.pyplot as plt
data=pd.read_csv('D:/Python Data Handling TL/python-data-handling/04-visual-data-exploration/data/student_performance_viz.csv')
print(data)

counts = data['track'].value_counts()

print('\nCategory Frequency:')
print(counts)

counts.plot(kind = 'bar',color='skyblue')
plt.title('Student Count by Track ')
plt.xlabel('Track')
plt.ylabel('Frequency')
plt.show()



box_summary = data.groupby('track')['exam_score'].agg(
    ['min','median','max']
)
q1 = data.groupby('track')['exam_score'].quantile(0.25)
q3 = data.groupby('track')['exam_score'].quantile(0.75)
box_summary['Q1'] = q1
box_summary['Q3'] = q3

box_summary.columns = ['Min','Median','Max','Q1','Q3']
box_summary = box_summary[['Min','Q1','Median','Q3','Max']]

print('\nGrouped Boxplot Statistics:')
print(box_summary)
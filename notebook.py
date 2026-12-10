# Which sampling location has the highest average nitrate concentration, and how much does it differ from the other locations?

import pandas as pd
df_complete = pd.read_csv('observations-2026-12-8T14_47_33.csv')

df = df_complete[df_complete["determinand.prefLabel"] == 'Nitrate as N']

df.shape

df.info()

df.describe()

def function1(data, column1, column2):
  averages = data.groupby(column1)[column2].mean()
  sorted_averages = averages.sort_values(ascending=False)
  max_average = sorted_averages.max()
  differences = max_average - sorted_averages
  sorted_differences = differences.sort_values
  return sorted_averages, sorted_differences

results_function1 = function1(df, 'samplingPoint.prefLabel', 'result')
print(results_function1)

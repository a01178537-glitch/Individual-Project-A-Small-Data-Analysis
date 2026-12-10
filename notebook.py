# Which sampling location has the highest average nitrate concentration, and how much does it differ from the other locations?

import pandas as pd
df_complete = pd.read_csv('observations-2026-12-8T14_47_33.csv')

df = df_complete[df_complete["determinand.prefLabel"] == 'Nitrate as N']

df.shape

df.info()

df.describe()

import pandas as pd

def average(data, column1, column2):
  averages = data.groupby(column1)[column2].mean()
  sorted_averages = averages.sort_values(ascending=False)
  return sorted_averages

results_averages = average(df, 'samplingPoint.prefLabel', 'result')


print(results_averages)

def differences(data, column1, column2):
  averages = data.groupby(column1)[column2].mean()
  sorted_averages = averages.sort_values(ascending=False)
  max_average = sorted_averages.max()
  differences = max_average - sorted_averages
  sorted_differences = differences.sort_values()
  return sorted_differences

results_differences = differences(df, 'samplingPoint.prefLabel', 'result')
print(results_differences)

def classify(value):
    if value < 1.13:
      return "Very Low"
    elif value <= 2.26:
      return "Low"
    elif value <= 4.51:
      return "Moderately low"
    elif value <= 6.77:
      return "Moderate"
    elif value <= 9.03:
      return "High"
    else:
      return "Very high"

averages = df.groupby('samplingPoint.prefLabel')['result'].mean()
sorted_averages = averages.sort_values(ascending=False)
print(sorted_averages)
# Map the classify function to each element in the Series

print(results_function2)

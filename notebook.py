# Which sampling location has the highest average nitrate concentration, and how much does it differ from the other locations?

import pandas as pd
df_complete = pd.read_csv('observations-2026-12-8T14_47_33.csv')

df = df_complete[df_complete["determinand.prefLabel"] == 'Nitrate as N']
df["result"] = pd.to_numeric(df["result"], errors="coerce")

df.shape

df.info()

df.describe()

averages = df.groupby('samplingPoint.prefLabel')['result'].mean()

list_averages = []
for value in averages:
  list_averages.append(value)

def max_place(list, data):
  """ Returns the name of the place with the highest average concentration"""
  maxlist = max(list)
  highest_value = maxlist
  highest_name = 0
  for key, value in data.items():
    if value == highest_value:
      highest_name = key
  return highest_name

maxname = max_place(list_averages, averages)
print(f"The place with the highest nitrate concentration is {maxname}")

sorted_averages = averages.sort_values(ascending=False)
max_average = sorted_averages.max()
differences = max_average - sorted_averages
sorted_differences = differences.sort_values()
print(f"The differences of Nitrate concentration compared to {maxname} are {sorted_differences}")


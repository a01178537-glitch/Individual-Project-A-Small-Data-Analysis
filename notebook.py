import pandas as pd
df_complete = pd.read_csv('observations-2026-12-8T14_47_33.csv')

df = df_complete[df_complete["determinand.prefLabel"] == 'Nitrate as N']
df["result"] = pd.to_numeric(df["result"], errors="coerce")

df.shape

df.info()

df.describe()

# Find the averages of each sampling point by their many results
averages = df.groupby('samplingPoint.prefLabel')['result'].mean()
# Create a list that contains the averages, without the names
list_averages = []
for value in averages:
  list_averages.append(value)

# Function that takes the highest value in the list, and finds the place with an equal value, returning the name of the place.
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

# Finds the highest average concentration and where it was found. 
# Then finds the difference between the maximum value to the other values.
# After, it sorts the data frame from the highest difference place to the lowest
max_average = averages.max()
differences = max_average - averages
sorted_differences = differences.sort_values(ascending=False)
print(f"The differences of Nitrate concentration compared to {maxname} are {sorted_differences}")

# Function that according to historical records of water quality, classifies a quantity of Nitrate as N found in the water.
def classify(value):
  """ Classifies nitrate concentrations into categories """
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

# Running the function with the different average concentrations
results_classify = classify(7.87), classify(8.4), classify(7.01), classify(5.67), classify(10.1), classify(4.73)
print(results_classify)

# Creating a bar plot that shows the average concentration in de different sampling points, compared to each other in a range of 1-10.
import matplotlib.pyplot as plt
averages.plot(kind="bar", title="Average Nitrate as N Concentration by Sampling Point")
plt.xlabel("Sampling Point")
plt.ylabel("mg/L")
plt.show()

# defining the function in the file values
%%writefile values.py
def classify(value):
  """ Classifies nitrate concentrations into categories """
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

# Checking the results of the function with assert in another file that imports the function.
%%writefile test_values.py

from values import classify


def test_low():
    assert classify(2.26) == "Low"

def test_moderate():
    assert classify(6.7) == "Moderate"

def test_high():
    assert classify(6.78) == "High"

#Checking with sys

import sys

!"{sys.executable}" -m pytest test_values.py -q

%%writefile names.py
def max_place(list, data):
  """ Returns the name of the place with the highest average concentration"""
  maxlist = max(list)
  highest_value = maxlist
  highest_name = 0
  for key, value in data.items():
    if value == highest_value:
      highest_name = key
  return highest_name

%%writefile test_names.py

from names import max_place

# The function is only tested once since it has only one possible outcome.
def test_name():
   averages = {"A": 10, "B": 20, "C": 15}
   list_averages = list(averages.values())

assert max_place(list_averages, averages) == "ROMAN RIVER BOUNSTEAD BRIDGE"

import sys

!"{sys.executable}" -m pytest test_values.py -q

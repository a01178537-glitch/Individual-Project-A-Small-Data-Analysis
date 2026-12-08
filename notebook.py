# Which sampling location has the highest average nitrate concentration, and how much does it differ from the other locations?

import pandas as pd
df_complete = pd.read_csv('observations-2026-12-8T14_47_33.csv')

df = df_complete[df_complete["determinand.prefLabel"] == 'Nitrate as N']

df.shape

df.info()

df.describe()

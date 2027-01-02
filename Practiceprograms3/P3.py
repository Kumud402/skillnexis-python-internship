#Use Pandas to load and analyze a CSV file.
#download pandas matplotlib python -m pip install terminal
#csv file marks.csv- text

import pandas as pd
data=pd.read_csv("marks.csv")
print(data)
print("\n")
print("Rows & columns-", data.shape)
print("\n")
print(data.head()) #data.head() displays the first 5 rows with all columns by default
print("\n")
print("Mean of marks-", data["marks"].mean())
print("Max of marks-", data["marks"].max())
print("Min of marks-", data["marks"].min())


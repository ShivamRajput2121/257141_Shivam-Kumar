import pandas as pd
data = {
    'Name': ['Ritik', 'Aman', 'Shivam', 'Alok'],
    'Age': [21, 19, 20, 23],
    'Marks': [85, 75, 95, 86]
}

df = pd.DataFrame(data)
print(df)
print(pd.__version__)
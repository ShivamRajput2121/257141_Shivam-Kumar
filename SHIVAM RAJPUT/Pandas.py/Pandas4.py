#series 

import pandas as pd

a = [1, 2, 3]

myvar = pd.Series(a)
myvar = pd.Series(a, index=['x', 'y', 'z'])
print(myvar["y"])

calories = {"day1": 420, "day2": 380, "day3": 390}

myvar = pd.Series(calories)

print(myvar)



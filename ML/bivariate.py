import pandas as pd
import matplotlib.pyplot as plt

#data

data={
    "Study_hours":[1,2,3,4,5,6,7,8],
    "Marks":[35,40,50,55,65,70,80,90]
    }

#create Dataframe
df=pd.DataFrame(data)

#display Dataset
print("Dataset:")
print(df)

#calculate correlation
correlation=df["Study_hours"].corr(df["Marks"])
print("\nCorrelation:",round(correlation,2))

#scatter plot
plt.scatter(df["Study_hours"],df["Marks"])
plt.title("Bivariate Analysis")
plt.xlabel("Study_hours")
plt.ylabel("Marks")
plt.grid(True)
plt.show()


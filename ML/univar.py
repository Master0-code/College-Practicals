import pandas as pd
import matplotlib.pyplot as plt

#Sample Dataset
data={
    "Marks":[45,50,55,60,65,70,75,80,85,90]
    }

#create Dataframe
df=pd.DataFrame(data)

#Dispaly Dataset
print("Dataset:")
print(df)

print("\n Statistical Summary")
print(df.describe())

#Basic dstatiscs
print("\n Mean:", df["Marks"].mean())
print("Median:",df["Marks"].median())
print("Maximum:",df["Marks"].max())
print("Maximum:",df["Marks"].max())

#histogram
plt.hist(df["Marks"],bins=5)
plt.title("Univariate analysis")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.grid(True)

plt.show()


import pandas as pd
import matplotlib.pyplot as plt

data = {
    "study_hours":[1,2,3,4,5,6,7,8],
    "marks":[90,80,70,50,40,30,20,10]
    }

df = pd.DataFrame(data)
print("Dataset")
print(df)

cr = df["study_hours"].corr(df["marks"])
print("\n correlation:",round(cr,2))
print("cr done")

plt.scatter(df["study_hours"], df["marks"])
plt.title("Bivariate Analysis")
plt.xlabel("study hours")
plt.ylabel("marks")
plt.grid(True)
plt.show()

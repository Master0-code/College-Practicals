import pandas as pd
import matplotlib.pyplot as plt

data={
    "square_foot":[300,400,500,600,750,800],
    "price":[32515,45384,55452,65154,74181,86472]
}

df=pd.DataFrame(data)

print("Dataset:")
print(df)

cr=df["square_foot"].corr(df["price"])
print(" correlation", round(cr,2))

plt.scatter(df["square_foot"],df["price"])
#plt.title(loc: "Literal['right']") ?????
plt.title("Bivariate Analysis")
plt.xlabel("Square FOOT")
plt.ylabel("PRICE ")
plt.grid(True)
plt.show()

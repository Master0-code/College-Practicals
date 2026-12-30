import pandas as pd
import matplotlib.pyplot as plt

data={
    "square_foot":[300,400,500,600,750,800],
    "price":[35000,45000,55000,65000,70000,80000]
}

df=pd.DataFrame(data)

print("Dataset:")
print(df)

correlation=df["square_foot"].corr(df["price"])
print(" correlation", round(correlation,2))

plt.scatter(df["square_foot"],df["price"])
plt.title("Bivariate Analysis")
plt.xlabel("square_foot")
plt.ylabel("price")
plt.grid(True)
plt.show()


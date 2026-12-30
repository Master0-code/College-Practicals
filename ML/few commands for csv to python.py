import pandas as pd
df=pd.read_csv("sdata.csv")
print(df)
print(df.head(2))
print(df.tail(2))
print(df.sample(2))

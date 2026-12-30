import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

data = {
    "sqrfoot": [1000,1200,1500,1800,2000],
    "price":[30,36,45,54,10]
    }

df= pd.DataFrame(data)

x= df[["sqrfoot"]]

y= df["price"]


m= LinearRegression()

m.fit(x,y)


nh=pd.DataFrame({"sqrfoot":[1700]})
prep=m.predict(nh)
print("sqrfoot=1700")
print("prep:",prep[0],"lakhs")
print("between 45 and 54 lakhs")


plt.scatter(df["sqrfoot"],df["price"],color="pink",label="something")
plt.plot(df["sqrfoot"], m.predict(x),color="purple",label="thingsome")

plt.title("ghar ka dam")
plt.xlabel("something")
plt.ylabel("thingsome(tens)")
plt.grid(True)

plt.show()

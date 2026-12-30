import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

#Create dataset using a dictionary

data={
    "SquareFoot":[1000,1200,1500,1800,2000],
    "Price":[30,36,54,60,65]
}

#covert dic. into datafreame
df=pd.DataFrame(data)

#independent variable(X)
X=df[["SquareFoot"]]

#dependetvarible(y)
y=df["Price"]

#Create the linear Tregression model

model=LinearRegression()

#tran the model

model.fit(X,y)

#prideict the price  of a 1700 sq.ft. house

new_house=pd.DataFrame({"SquareFoot":[1700]})
predicted_price=model.predict(new_house)
print("sqarefoot=1700")
print("Predicted PRice:",predicted_price[0], "Lakhs")


#Plot the data and regression line
plt.scatter(df["SquareFoot"],df["Price"],color="blue",label="actual Data")
plt.plot(df["SquareFoot"],model.predict(X),color="red",label="Regression")

plt.title("House price prediction")
plt.xlabel("Square Foot")
plt.ylabel("Price (Lakhs)")
plt.legend()
plt.grid(True)
plt.show()
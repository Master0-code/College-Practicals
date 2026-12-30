import numpy as np
from sklearn.linear_model import LinearRegression
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error,r2_score


ds=pd.read_csv('healthdata.csv')

x=ds[["Duration","Pulse","maxpulse",]]
y=ds["price"]

x_train,x_test_,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=42)

model=LinearRegression()
model.fit(x_train,y_train)

y_pred=model.predict(x_test)
print(y_test)
print(x_test)
print(f"The predicted value={y_pred}")

print("coefficient:",model.coef_)
print("intercept:",model.intercept_)

mse=mean_squared_error(y_test,y_pred)
print("mse:",mse)
r2=r2_score(y_test,y_pred)
print("r2",r2)

df1=pd.DataFrame({'actual vales':y_test,'predicted value':y_pred})
print(df1)

new_data=pd.DataFrame({"Duration":[45,30],"Pulse":[90,78],"maxpulse":[127,135]})
predicted_val=model.predict(new_data)
print("\n Predicted Durationn for calories",predicted_val)

plt.sctter(y_test,y_pred,color='blue',lavbel='Actual data')
plt.plot([y_train.min(),y_train.max()])

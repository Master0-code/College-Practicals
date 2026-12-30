import numpy as np 
from sklearn.linear_model import LinearRegression
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error,r2_score

sizeofhouse:[100,200,250,150,300,350,280,360,170,210]
rooms:[2,2,3,3,4,2,4,3,1,1]
years:[5,6,7,8,2,3,4,8,9,10]
price:[200000,250000,30000,210000,250000,330000,290000,260000,300000,275000]

data={'sizeofhouse':[100,200,250,150,300,350,280,360,170,210],
      'rooms':[2,2,3,3,4,2,4,3,1,1],
      'years':[5,6,7,8,2,3,4,8,9,10],
      'price':[200000,250000,30000,210000,250000,330000,290000,260000,300000,275000]
      }

ds=pd.DataFrame(data)
print(ds)

X=ds[["sizeofhouse","rooms","years"]]
y=ds["price"]
X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.2,random_state=42)

model=LinearRegression()
model.fit(X_train,y_train)

y_pred=model.predict(X_test)
print(y_test)
print(X_test)
print(f"The predicted value={y_pred}")

print("coefficient:",model.coef_)
print("intercept:",model.intercept_)

#model evaluation
mse=mean_squared_error(y_test,y_pred)
print("mse:",mse)#lower mse means mdel is best fit.
#root mean square error
r2=r2_score(y_test,y_pred)
print("r2:",r2)

df1=pd.DataFrame({'actual values':y_test,'predicted _values':y_pred})
print(df1)

new_data=pd.DataFrame({"sizeofhouse":[550,600],"rooms":[3,3],"years":[7,8]})
predicted_val=model.predict(new_data)
print("\nPredicted Marks of sizeofhouse=[550,600],rooms=[3,3],years=[7,8]",predicted_val[0])

plt.scatter(y_test,y_pred,color='blue',label='Actual data')
plt.plot([y_train.min(),y_train.max()],[y_train.min(),y_train.max()],
         "r--",linewidth=2,label="prerfect Prediction Line")

plt.xlabel('Actural values')
plt.ylabel('Predited values')
plt.title('Multi Linear Regression')
plt.legend()
plt.show()


         



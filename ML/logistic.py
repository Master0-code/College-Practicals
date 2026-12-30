import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

x=np.array([3.78,2.44,2.09,0.14,1.72,1.65,4.92,4.37,4.96,4.52,3.69,5.88]).reshape(-1,1)
y=np.array([0,0,0,0,0,0,1,1,1,1,1,1])

x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.33,random_state=42)

model=LogisticRegression(solver='liblinear',random_state=0)

model.fit(x_train,y_train)

y_pred=model.predict(x_test)

print(y_pred)
print(y_test)

accuracy=accuracy_score(y_test,y_pred)

print(f"Accuracy:{accuracy:.2f}")

new_data=np.array([3.46]).reshape(-1,1)

prediction=model.predict(new_data)

print(f"Prediction for input 3.46:{prediction[0]}")


from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

data={
    "StudyHours":[[1],[2],[3],[4],[5],[6], [7],[8],[9],[10]],

    "Result":[0,0,0,0,0,
        1,1,1,1,1]
                    
}
X=data["StudyHours"]
y=data["Result"]

X_train,X_test,y_train,y_test=train_test_split(
    X,y,test_size=0.20,random_state=42
)

model=LogisticRegression()

model.fit(X_train,y_train)

y_pred=model.predict(X_test)

print("Testing Data",X_test)
print("Actual Result:",y_test)
print("Predicted Result:",y_pred)

new_student=[[14]]

prediction=model.predict(new_student)

print("\n New student study hours:",new_student[0],[0])


if prediction[0]==1:
    print("predicted result: PASS")
else:
    print("Pridected result: FAIL")

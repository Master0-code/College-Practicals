from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix
from sklearn.linear_model import  LogisticRegression
from sklearn.metrics import accuracy_score,precision_score,recall_score,f1_score,roc_auc_score,classification_report
import matplotlib.pyplot as plt
from sklearn.metrics import ConfusionMatrixDisplay,confusion_matrix

x,y=make_classification(n_samples=15000,n_features=25,n_classes=2,random_state=42)
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.3,random_state=42)

logreg=LogisticRegression(max_iter=200,solver='liblinear',random_state=42)

logreg.fit(x_train,y_train)
y_pred_lr=logreg.predict(x_test)

print("Logistic Regressionj Result")
print("Accuracy:",accuracy_score(y_test,y_pred_lr))
print("Precision:",precision_score(y_test,y_pred_lr))


print("Recall:",recall_score(y_test,y_pred_lr))
print("F1:",f1_score(y_test,y_pred_lr))

print("\n Classification Report:",classification_report(y_test,y_pred_lr))

cm=confusion_matrix(y_test,y_pred_lr)
disp=ConfusionMatrixDisplay(confusion_matrix=cm,display_labels=logreg.classes_)
disp.plot(cmap='Blues')
plt.title("confusion Matrix- Logistic regression")
plt.show()
print("Confusion matrix(row=actual, cols=predicted):\n",cm)

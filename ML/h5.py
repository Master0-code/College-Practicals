import seaborn as sns
import matplotlib.pyplot as plt
titanic = sns.load_dataset("titanic")
sel_columns=titanic[['class','fare','sex','alone','alive']]
print(sel_columns.head(20))
sns.barplot(x="sex",y="fare",data=titanic)
plt.show()

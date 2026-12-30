#can remove the start timers and all... its useless and does not do anything for the MODEL...
import time
start_time = time.perf_counter()

lazy import warnings
warnings.filterwarnings('ignore')

lazy import pandas as pd
lazy from sklearn.model_selection import train_test_split
lazy from sklearn.ensemble import RandomForestClassifier
lazy from sklearn.metrics import accuracy_score, classification_report

# 1. Load dataset (treat 'NA' as missing values)
weather_data = pd.read_csv(r'E:\practicals\Advance Machine Learning\weather.csv', na_values=['NA'])

# 2. Drop rows where target is missing, and remove RISK_MM (causes target leakage)
weather_data = weather_data.dropna(subset=['RainTomorrow'])
weather_data = weather_data.drop(columns=['RISK_MM'], errors='ignore')

# 3. Map target ('Yes' -> 1, 'No' -> 0)
y = weather_data['RainTomorrow'].map({'No': 0, 'Yes': 1})
x = weather_data.drop(columns=['RainTomorrow'])

# 4. Handle missing values & encode categorical columns (Wind directions, RainToday)
num_cols = x.select_dtypes(include=['number']).columns.tolist()
cat_cols = x.select_dtypes(exclude=['number']).columns.tolist()

x[num_cols] = x[num_cols].fillna(x[num_cols].median())
for col in cat_cols:
    x[col] = x[col].fillna(x[col].mode()[0])

x = pd.get_dummies(x, columns=cat_cols, drop_first=True)

# 5. Train/Test Split & Model Training
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)

classifier = RandomForestClassifier(n_estimators=100, random_state=42)
classifier.fit(x_train, y_train)

# 6. Evaluation
y_pred = classifier.predict(x_test)
a = accuracy_score(y_test, y_pred)
classifier_rep = classification_report(y_test, y_pred)

print(f"Accuracy: {a:.2f}")
print("\nclassification report==== \n", classifier_rep)

# 7. Sample Prediction
s = x_test.iloc[0:1]
p = classifier.predict(s)
print(f"Predicted RainTomorrow: {'Yes' if p[0] == 1 else 'No'}")

# 8. Print total execution time
end_time = time.perf_counter()
print(f"\nTotal Execution Time: {end_time - start_time:.4f} seconds")





#lazy import does not make that much of a difference... so... it is not like... very good... but when you are using multiple libraries and using imports on GUIs or CLIs then use it...
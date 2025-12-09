import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib

df = pd.read_csv("sample_water_data.csv")
df.dropna(inplace=True)

# Make feature names lowercase
df.columns = [col.lower() for col in df.columns]

X = df.drop("potability", axis=1)
y = df["potability"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

joblib.dump(model, "water_potability_model.pkl")
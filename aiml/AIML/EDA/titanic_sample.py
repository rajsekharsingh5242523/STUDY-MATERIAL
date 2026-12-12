import pandas as pd
from sklearn.model_selection import train_test_split 
from sklearn.linear_model import LogisticRegression 
from sklearn.metrics import accuracy_score 


data = pd.read_csv("RAJASS1SCV.csv")
data = data[data["Surv"].isin([0, 1])].copy()

data["Age"] = data["Age"].fillna(data["Age"].median())
data["Emb"] = data["Emb"].fillna(data["Emb"].mode()[0]) 

data["Sex"] = data["Sex"].map({
    "male": 1,
    "female": 0
}) 

data = pd.get_dummies(data, columns=["Emb"], drop_first=True) 
        

df = data.drop(columns=["Cabin","Id","Name"])
print(df.head())
print(df.tail())


X = df.drop(columns=["Surv"])
Y = df["Surv"]

X_train, X_test, Y_train, Y_test = train_test_split( X, Y, test_size=0.2, random_state=42 ) 

model = LogisticRegression(max_iter=1000) 
model.fit(X_train, Y_train) 
Y_pred = model.predict(X_test) 

accuracy = accuracy_score(Y_test, Y_pred) 
print("Cleaned dataset saved to titanic_cleaned.csv") 
print("Test Accuracy:",accuracy) 
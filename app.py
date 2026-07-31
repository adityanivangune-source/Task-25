import pandas as pd
import joblib

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.model_selection import GridSearchCV
from sklearn.model_selection import RandomizedSearchCV

from sklearn.svm import SVC
from sklearn.ensemble import RandomForestClassifier
from sklearn.ensemble import AdaBoostClassifier
from sklearn.ensemble import GradientBoostingClassifier

from sklearn.metrics import accuracy_score
iris = load_iris()

X = iris.data
y = iris.target

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)
best_acc = 0
best_model = None

for C in [1, 10, 20]:
    for kernel in ["linear", "rbf"]:

        svm = SVC(C=C, kernel=kernel)

        svm.fit(X_train, y_train)

        score = svm.score(X_test, y_test)

        print(C, kernel, score)

        if score > best_acc:
            best_acc = score
            best_model = svm

print("Best Manual Accuracy:", best_acc)
param_grid = {
    "C": [1, 10, 20],
    "kernel": ["linear", "rbf"]
}

grid = GridSearchCV(
    SVC(),
    param_grid,
    cv=5
)

grid.fit(X_train, y_train)

print("Grid Best:", grid.best_params_)
print("Grid Score:", grid.best_score_)
random = RandomizedSearchCV(
    SVC(),
    param_distributions=param_grid,
    n_iter=5,
    cv=5,
    random_state=42
)

random.fit(X_train, y_train)

print("Random Best:", random.best_params_)
print("Random Score:", random.best_score_)
models = {

    "Random Forest":
    RandomForestClassifier(
        n_estimators=100,
        random_state=42
    ),

    "AdaBoost":
    AdaBoostClassifier(
        n_estimators=100,
        random_state=42
    ),

    "Gradient Boosting":
    GradientBoostingClassifier(
        n_estimators=100,
        learning_rate=0.1,
        random_state=42
    )
}

result = []

for name, model in models.items():

    model.fit(X_train, y_train)

    pred = model.predict(X_test)

    acc = accuracy_score(y_test, pred)

    result.append([name, round(acc,4)])

table = pd.DataFrame(
    result,
    columns=["Model","Accuracy"]
)

print(table)
joblib.dump(best_model, "best_model.pkl")

print("Model Saved Successfully")
import streamlit as st
import joblib

model = joblib.load("best_model.pkl")

st.title("Iris Flower Prediction")

sl = st.number_input("Sepal Length")
sw = st.number_input("Sepal Width")
pl = st.number_input("Petal Length")
pw = st.number_input("Petal Width")

if st.button("Predict"):

    pred = model.predict([[sl, sw, pl, pw]])

    flowers = ["Setosa", "Versicolor", "Virginica"]

    st.success("Prediction : " + flowers[pred[0]])
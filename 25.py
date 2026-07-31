# from sklearn.datasets import load_iris
# from sklearn.model_selection import train_test_split
# from sklearn.neighbors import KNeighborsClassifier

# Load dataset
#iris = load_iris()
# X = iris.data
# y = iris.target

# # Train-Test Split
# X_train, X_test, y_train, y_test = train_test_split(
#     X, y, test_size=0.33, random_state=42
# )

# best_k = 0
# best_score = 0

# # Try different values of K
# for k in [3, 5, 7, 11, 13, 15]:
#     model = KNeighborsClassifier(n_neighbors=k)
#     model.fit(X_train, y_train)

#     score = model.score(X_test, y_test)

#     print("K =", k, " Accuracy =", round(score, 4))

#     if score > best_score:
#         best_score = score
#         best_k = k

# print("\nBest K =", best_k)
# print("Highest Accuracy =", round(best_score, 4))

# from sklearn.datasets import load_iris
# from sklearn.model_selection import train_test_split
# from sklearn.svm import SVC

# # Load dataset
# iris = load_iris()
# X = iris.data
# y = iris.target

# # Train-Test Split (same as Q1)
# X_train, X_test, y_train, y_test = train_test_split(
#     X, y, test_size=0.33, random_state=42
# )

# best_accuracy = 0
# best_C = None
# best_kernel = None

# # Try different combinations
# for C in [1, 10, 20]:
#     for kernel in ["linear", "rbf"]:

#         model = SVC(C=C, kernel=kernel)

#         model.fit(X_train, y_train)

#         accuracy = model.score(X_test, y_test)

#         print(f"C = {C}, Kernel = {kernel}, Accuracy = {accuracy:.4f}")

#         if accuracy > best_accuracy:
#             best_accuracy = accuracy
#             best_C = C
#             best_kernel = kernel

# print("\nBest Hyperparameters")
# print("C =", best_C)
# print("Kernel =", best_kernel)
# print("Best Accuracy =", round(best_accuracy, 4))

# import pandas as pd

# from sklearn.datasets import load_iris
# from sklearn.model_selection import train_test_split, GridSearchCV
# from sklearn.svm import SVC

# # Load Dataset
# iris = load_iris()
# X = iris.data
# y = iris.target

# # Train-Test Split
# X_train, X_test, y_train, y_test = train_test_split(
#     X, y, test_size=0.33, random_state=42
# )

# # Parameter Grid
# param_grid = {
#     "C": [1, 10, 20],
#     "kernel": ["linear", "rbf"]
# }

# # Grid Search
# grid = GridSearchCV(
#     estimator=SVC(),
#     param_grid=param_grid,
#     cv=5,
#     scoring="accuracy"
# )

# # Train
# grid.fit(X_train, y_train)

# # Results
# results = pd.DataFrame(grid.cv_results_)

# print(results[["param_C", "param_kernel", "mean_test_score"]])

# print("\nBest Parameters:", grid.best_params_)
# print("Best Score:", round(grid.best_score_, 4))

# import pandas as pd

# from sklearn.datasets import load_iris
# from sklearn.model_selection import train_test_split, RandomizedSearchCV
# from sklearn.svm import SVC

# # Load Dataset
# iris = load_iris()
# X = iris.data
# y = iris.target

# # Train-Test Split
# X_train, X_test, y_train, y_test = train_test_split(
#     X, y, test_size=0.33, random_state=42
# )

# # Parameter Grid
# param_dist = {
#     "C": [1, 10, 20],
#     "kernel": ["linear", "rbf"]
# }

# # Randomized Search
# random_search = RandomizedSearchCV(
#     estimator=SVC(),
#     param_distributions=param_dist,
#     n_iter=5,
#     cv=5,
#     scoring="accuracy",
#     random_state=42
# )

# # Train Model
# random_search.fit(X_train, y_train)

# # Results
# results = pd.DataFrame(random_search.cv_results_)

# print(results[["param_C", "param_kernel", "mean_test_score"]])

# print("\nBest Parameters:", random_search.best_params_)
# print("Best Score:", round(random_search.best_score_, 4))

# from sklearn.datasets import load_iris
# from sklearn.model_selection import train_test_split
# from sklearn.ensemble import RandomForestClassifier
# from sklearn.metrics import accuracy_score

# # Load Dataset
# iris = load_iris()

# X = iris.data
# y = iris.target

# # Train-Test Split
# X_train, X_test, y_train, y_test = train_test_split(
#     X,
#     y,
#     test_size=0.2,
#     stratify=y,
#     random_state=42
# )

# # Create Random Forest Model
# model = RandomForestClassifier(
#     n_estimators=100,
#     random_state=42
# )

# # Train Model
# model.fit(X_train, y_train)

# # Prediction
# y_pred = model.predict(X_test)

# # Accuracy
# accuracy = accuracy_score(y_test, y_pred)

# print("Accuracy Score:", round(accuracy, 4))

# from sklearn.datasets import load_iris
# from sklearn.model_selection import train_test_split
# from sklearn.ensemble import AdaBoostClassifier, GradientBoostingClassifier
# from sklearn.metrics import accuracy_score

# # Load Dataset
# iris = load_iris()

# X = iris.data
# y = iris.target

# # Train-Test Split
# X_train, X_test, y_train, y_test = train_test_split(
#     X,
#     y,
#     test_size=0.2,
#     random_state=42,
#     stratify=y
# )

# # AdaBoost Model
# ada = AdaBoostClassifier(
#     n_estimators=100,
#     random_state=42
# )

# ada.fit(X_train, y_train)

# ada_pred = ada.predict(X_test)

# print("AdaBoost Accuracy:", round(accuracy_score(y_test, ada_pred), 4))

# # Gradient Boosting Model
# gb = GradientBoostingClassifier(
#     n_estimators=100,
#     learning_rate=0.1,
#     random_state=42
# )

# gb.fit(X_train, y_train)

# gb_pred = gb.predict(X_test)

# print("Gradient Boosting Accuracy:", round(accuracy_score(y_test, gb_pred), 4))

# from sklearn.datasets import load_iris
# from sklearn.model_selection import train_test_split
# from sklearn.metrics import accuracy_score
# from xgboost import XGBClassifier

# # Load Dataset
# iris = load_iris()

# X = iris.data
# y = iris.target

# # Train-Test Split
# X_train, X_test, y_train, y_test = train_test_split(
#     X,
#     y,
#     test_size=0.2,
#     random_state=42,
#     stratify=y
# )

# # Create XGBoost Model
# model = XGBClassifier(
#     n_estimators=100,
#     learning_rate=0.1,
#     max_depth=3,
#     random_state=42,
#     use_label_encoder=False,
#     eval_metric="mlogloss"
# )

# # Train Model
# model.fit(X_train, y_train)

# # Prediction
# y_pred = model.predict(X_test)

# # Accuracy
# accuracy = accuracy_score(y_test, y_pred)

# print("XGBoost Accuracy:", round(accuracy, 4))

# import pandas as pd

# from sklearn.datasets import load_iris
# from sklearn.model_selection import train_test_split, GridSearchCV
# from sklearn.ensemble import RandomForestClassifier

# # Load Dataset
# iris = load_iris()

# X = iris.data
# y = iris.target

# # Train-Test Split
# X_train, X_test, y_train, y_test = train_test_split(
#     X,
#     y,
#     test_size=0.2,
#     random_state=42,
#     stratify=y
# )

# # Parameter Grid
# param_grid = {
#     "n_estimators": [50, 100, 150],
#     "max_depth": [3, 5, 7]
# }

# # Random Forest Model
# rf = RandomForestClassifier(random_state=42)

# # Grid Search
# grid = GridSearchCV(
#     estimator=rf,
#     param_grid=param_grid,
#     cv=5,
#     scoring="accuracy"
# )

# # Train Model
# grid.fit(X_train, y_train)

# # Results
# results = pd.DataFrame(grid.cv_results_)

# print(results[["param_n_estimators",
#                "param_max_depth",
#                "mean_test_score"]])

# print("\nBest Parameters:", grid.best_params_)
# print("Best Score:", round(grid.best_score_, 4))

# import pandas as pd

# from sklearn.datasets import load_iris
# from sklearn.model_selection import train_test_split
# from sklearn.metrics import accuracy_score

# from sklearn.svm import SVC
# from sklearn.ensemble import RandomForestClassifier
# from sklearn.ensemble import AdaBoostClassifier
# from sklearn.ensemble import GradientBoostingClassifier
# from xgboost import XGBClassifier

# # Load Dataset
# iris = load_iris()

# X = iris.data
# y = iris.target

# # Train-Test Split
# X_train, X_test, y_train, y_test = train_test_split(
#     X,
#     y,
#     test_size=0.2,
#     random_state=42,
#     stratify=y
# )

# # Models
# models = {

#     "SVM": SVC(C=10, kernel="linear"),

#     "Random Forest": RandomForestClassifier(
#         n_estimators=100,
#         random_state=42
#     ),

#     "AdaBoost": AdaBoostClassifier(
#         n_estimators=100,
#         random_state=42
#     ),

#     "Gradient Boosting": GradientBoostingClassifier(
#         n_estimators=100,
#         learning_rate=0.1,
#         random_state=42
#     ),

#     "XGBoost": XGBClassifier(
#         n_estimators=100,
#         learning_rate=0.1,
#         max_depth=3,
#         random_state=42,
#         use_label_encoder=False,
#         eval_metric="mlogloss"
#     )
# }

# result = []

# # Train and Evaluate
# for name, model in models.items():

#     model.fit(X_train, y_train)

#     pred = model.predict(X_test)

#     acc = accuracy_score(y_test, pred)

#     result.append([name, round(acc, 4)])

# # Comparison Table
# df = pd.DataFrame(result, columns=["Model", "Accuracy"])

# print(df)

# # Best Model
# best = df.loc[df["Accuracy"].idxmax()]

# print("\nBest Model :", best["Model"])
# print("Accuracy :", best["Accuracy"])
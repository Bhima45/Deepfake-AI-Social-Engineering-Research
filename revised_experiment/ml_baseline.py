import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import (
    accuracy_score, precision_score,
    recall_score, f1_score, confusion_matrix
)

path = "revised_experiment/data/"
train = pd.read_csv(path + "train.csv")
test = pd.read_csv(path + "test.csv")

model = Pipeline([
    ("tfidf", TfidfVectorizer(
        max_features=10000,
        stop_words="english"
    )),
    ("classifier", LogisticRegression(
        max_iter=1000,
        random_state=42
    ))
])

model.fit(train["Message"], train["label"])
pred = model.predict(test["Message"])
actual = test["label"]

results = {
    "Model": "TF-IDF + Logistic Regression",
    "Accuracy": accuracy_score(actual, pred),
    "Precision": precision_score(actual, pred, zero_division=0),
    "Recall": recall_score(actual, pred, zero_division=0),
    "F1": f1_score(actual, pred, zero_division=0)
}

print("MACHINE LEARNING BASELINE")
print("Training emails:", len(train))
print("Testing emails:", len(test))
print()

for key, value in results.items():
    print(key, ":", value)

print("\nConfusion Matrix:")
print(confusion_matrix(actual, pred))

pd.DataFrame([results]).to_csv(
    "revised_experiment/ml_results.csv",
    index=False
)

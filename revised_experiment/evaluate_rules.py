import pandas as pd
import re
from original_rules import rules as original
from improved_rules import rules as improved
from sklearn.metrics import (
    accuracy_score, precision_score,
    recall_score, f1_score
)

df = pd.read_csv("revised_experiment/data/train.csv")
results = []

for name, rules in [("Original", original),
                    ("Improved", improved)]:
    scores = df["Message"].apply(
        lambda msg: sum(
            bool(re.search(p, str(msg), re.I))
            for p in rules.values()
        )
    )

    for threshold in [1, 2, 3]:
        actual = df["label"]
        pred = (scores >= threshold).astype(int)

        results.append({
            "Model": name,
            "Threshold": threshold,
            "Accuracy": accuracy_score(actual, pred),
            "Precision": precision_score(actual, pred, zero_division=0),
            "Recall": recall_score(actual, pred, zero_division=0),
            "F1": f1_score(actual, pred, zero_division=0)
        })

results = pd.DataFrame(results)
print("REAL EMAIL TRAINING RESULTS")
print("Total emails:", len(df))
print(results.round(4).to_string(index=False))
results.to_csv(
    "revised_experiment/training_rule_results.csv",
    index=False
)

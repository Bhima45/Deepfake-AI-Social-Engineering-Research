import pandas as pd
import matplotlib.pyplot as plt

path = "revised_experiment/"

rules = pd.read_csv(path + "testing_rule_results.csv")
rules = rules[rules["Threshold"] == 1]

ml = pd.read_csv(path + "ml_results.csv")

metrics = ["Accuracy", "Precision", "Recall", "F1"]

comparison = pd.concat([
    rules[["Model"] + metrics],
    ml[["Model"] + metrics]
], ignore_index=True)

comparison.to_csv(
    path + "final_model_comparison.csv",
    index=False
)

print("FINAL MODEL COMPARISON")
print(comparison.round(4).to_string(index=False))

graph = comparison.set_index("Model")[metrics].T * 100

ax = graph.plot(
    kind="bar",
    figsize=(10, 6),
    color=["#4472C4", "#ED7D31", "#70AD47"]
)

plt.title("Phishing Email Detection Performance")
plt.ylabel("Performance (%)")
plt.xlabel("Evaluation Metrics")
plt.ylim(0, 110)
plt.xticks(rotation=0)
plt.legend(loc="lower right")
plt.grid(axis="y", alpha=0.3)

for container in ax.containers:
    ax.bar_label(container, fmt="%.1f", fontsize=8)

plt.tight_layout()
plt.savefig(path + "final_model_comparison.pdf")
plt.savefig(path + "final_model_comparison.png", dpi=300)

print("\nFinal comparison graphs saved successfully.")

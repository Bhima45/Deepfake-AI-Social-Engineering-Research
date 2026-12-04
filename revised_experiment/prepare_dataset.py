import pandas as pd
from sklearn.model_selection import train_test_split

path = "revised_experiment/data/"

phishing = pd.read_csv(path + "Nazario.csv")
legitimate = pd.read_csv(path + "SpamAssasin.csv")

phishing = phishing[phishing["label"] == 1]
legitimate = legitimate[legitimate["label"] == 0]

df = pd.concat([phishing, legitimate], ignore_index=True)

df["Message"] = (
    df["subject"].fillna("") + " " +
    df["body"].fillna("")
).str.strip()

df = df[["Message", "label"]]
df = df[df["Message"] != ""]
df = df.drop_duplicates(subset=["Message"], keep=False)

balanced = pd.concat([
    df[df["label"] == 0].sample(n=1000, random_state=42),
    df[df["label"] == 1].sample(n=1000, random_state=42)
])

balanced = balanced.sample(frac=1, random_state=42)
balanced.to_csv(path + "real_email_dataset.csv", index=False)

df = pd.read_csv(path + "real_email_dataset.csv")

train, test = train_test_split(
    df,
    test_size=0.20,
    random_state=42,
    stratify=df["label"]
)

train.to_csv(path + "train.csv", index=False)
test.to_csv(path + "test.csv", index=False)

print("Dataset preparation completed successfully.")
print("Total emails:", len(df))
print("Training emails:", len(train))
print("Testing emails:", len(test))

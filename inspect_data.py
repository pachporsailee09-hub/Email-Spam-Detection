import pandas as pd

data = pd.read_csv("dataset/cleaned_emails.csv")

print("\nHAM EMAIL EXAMPLES:\n")

for message in data[data["label"] == "ham"]["message"].head(5):
    print(message[:500])
    print("-------------------")

print("\nSPAM EMAIL EXAMPLES:\n")

for message in data[data["label"] == "spam"]["message"].head(5):
    print(message[:500])
    print("-------------------")
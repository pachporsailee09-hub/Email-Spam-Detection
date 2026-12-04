import pandas as pd
import re

# Load both datasets
original_data = pd.read_csv("dataset/cleaned_rebuilt.csv")
custom_data = pd.read_csv("dataset/custom_emails.csv")


# Clean custom email messages
def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"http\S+|www\S+", "", text)
    text = re.sub(r"\S+@\S+", "", text)
    text = re.sub(r"\d+", "", text)
    text = re.sub(r"[^a-z\s]", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


custom_data["message"] = custom_data["message"].apply(clean_text)

# Combine datasets
final_data = pd.concat(
    [original_data, custom_data],
    ignore_index=True
)

# Remove empty values
final_data = final_data.dropna(subset=["message", "label"])

# Remove duplicate messages
final_data = final_data.drop_duplicates(subset=["message"])

# Save as a NEW file
final_data.to_csv("dataset/final_emails.csv", index=False)

# Display results
print("\nDatasets combined successfully!")

print("Total emails:", len(final_data))

print("\nHam emails:", len(final_data[final_data["label"] == "ham"]))

print("Spam emails:", len(final_data[final_data["label"] == "spam"]))

print("\nSaved to dataset/final_emails.csv")

import pandas as pd
import re

# Load the dataset
data = pd.read_csv("dataset/emails.csv")

print("Original dataset size:", len(data))


# Function to clean email messages
def clean_text(text):

    # Convert text into lowercase
    text = text.lower()

    # Remove website URLs
    text = re.sub(r"http\S+|www\S+", "", text)

    # Remove email addresses
    text = re.sub(r"\S+@\S+", "", text)

    # Remove numbers
    text = re.sub(r"\d+", "", text)

    # Remove special characters
    text = re.sub(r"[^a-z\s]", "", text)

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text).strip()

    return text


# Remove empty values
data.dropna(subset=["message", "label"], inplace=True)

# Remove duplicate emails
data.drop_duplicates(subset=["message"], inplace=True)

# Clean email messages
data["message"] = data["message"].apply(clean_text)

# Remove messages that become empty after cleaning
data = data[data["message"].str.strip() != ""]

# Save cleaned dataset
data.to_csv("dataset/cleaned_rebuilt.csv", index=False)

# Display results
print("\nPreprocessing completed successfully!")

print("Cleaned dataset size:", len(data))

print("\nHam emails:", len(data[data["label"] == "ham"]))

print("Spam emails:", len(data[data["label"] == "spam"]))

print("\nCleaned email examples:")
print(data.head())

import os
import re
import pandas as pd
from email import policy
from email.parser import BytesParser

DATASET_FOLDER = "dataset"

# Dataset folder names and their labels
DATASET_FOLDERS = {
    "easy_ham": "ham",
    "easy_ham_2": "ham",
    "hard_ham": "ham",
    "spam_2": "spam"
}

messages = []


def extract_body(file_path):
    try:
        with open(file_path, "rb") as file:
            msg = BytesParser(policy=policy.default).parse(file)

        # Try to get plain text first
        body = msg.get_body(preferencelist=("plain",))

        # If plain text is unavailable, try HTML
        if body is None:
            body = msg.get_body(preferencelist=("html",))

        if body is None:
            return ""

        content = body.get_content()

        # Remove HTML tags if the email contains HTML
        content = re.sub(r"<[^>]+>", " ", content)

        return content.strip()

    except Exception:
        return ""


# Find all available dataset folders
for folder_name, label in DATASET_FOLDERS.items():

    found_folders = []

    for root, dirs, files in os.walk(DATASET_FOLDER):
        if os.path.basename(root) == folder_name:
            found_folders.append(root)

    if not found_folders:
        print("Folder not found:", folder_name)
        continue

    for folder_path in found_folders:
        print("\nReading:", folder_path)

        for root, dirs, files in os.walk(folder_path):
            for filename in files:

                file_path = os.path.join(root, filename)

                message = extract_body(file_path)

                if message:
                    messages.append({
                        "message": message,
                        "label": label
                    })


# Create CSV file
data = pd.DataFrame(messages)

data.drop_duplicates(subset=["message"], inplace=True)

data.to_csv("dataset/emails.csv", index=False)

print("\n------------------------------")
print("EMAIL EXTRACTION COMPLETED")
print("------------------------------")

print("\nTotal emails:", len(data))
print("\nEmail counts:")
print(data["label"].value_counts())

print("\nSaved to dataset/emails.csv")
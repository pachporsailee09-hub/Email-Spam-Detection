
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter
import re

# Load cleaned dataset
data = pd.read_csv("dataset/cleaned_emails.csv")

# Display basic information
print("Total Emails:", len(data))

print("\nEmail Category Count:")
print(data["label"].value_counts())

# Calculate email counts
ham_count = len(data[data["label"] == "ham"])
spam_count = len(data[data["label"] == "spam"])

print("\nHam Emails:", ham_count)
print("Spam Emails:", spam_count)


# Graph 1: Spam vs Ham emails
plt.figure(figsize=(6, 4))

sns.countplot(data=data, x="label")

plt.title("Spam vs Ham Email Count")
plt.xlabel("Email Category")
plt.ylabel("Number of Emails")

plt.savefig("dataset/email_count.png")
plt.show()


# Find most common words
def get_common_words(category):

    messages = data[data["label"] == category]["message"]

    words = []

    for message in messages:
        words.extend(re.findall(r"\b[a-z]+\b", str(message)))

    return Counter(words).most_common(10)


# Most common Spam words
spam_words = get_common_words("spam")

print("\nTop 10 Spam Words:")
print(spam_words)


# Most common Ham words
ham_words = get_common_words("ham")

print("\nTop 10 Ham Words:")
print(ham_words)


# Graph 2: Most common Spam words
spam_df = pd.DataFrame(spam_words, columns=["Word", "Count"])

plt.figure(figsize=(9, 5))

sns.barplot(data=spam_df, x="Count", y="Word")

plt.title("Top 10 Common Spam Words")

plt.savefig("dataset/spam_words.png")
plt.show()


# Graph 3: Most common Ham words
ham_df = pd.DataFrame(ham_words, columns=["Word", "Count"])

plt.figure(figsize=(9, 5))

sns.barplot(data=ham_df, x="Count", y="Word")

plt.title("Top 10 Common Ham Words")

plt.savefig("dataset/ham_words.png")
plt.show()


print("\nEDA completed successfully!")

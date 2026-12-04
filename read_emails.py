import os

# Dataset folder paths
ham_folder = "dataset/20030228_easy_ham_2.tar/20030228_easy_ham_2/easy_ham_2"

spam_folder = "dataset/20050311_spam_2.tar/20050311_spam_2/spam_2"

# Count genuine emails
ham_emails = os.listdir(ham_folder)

# Count spam emails
spam_emails = os.listdir(spam_folder)

print("Total Ham Emails:", len(ham_emails))
print("Total Spam Emails:", len(spam_emails))
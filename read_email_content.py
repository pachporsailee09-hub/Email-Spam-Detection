
import os

ham_folder = "dataset/20030228_easy_ham_2.tar/20030228_easy_ham_2/easy_ham_2"

# Get email file names
ham_emails = os.listdir(ham_folder)

# Select the first email
first_email = ham_emails[0]

# Create complete file path
file_path = os.path.join(ham_folder, first_email)

# Open and read the email
with open(file_path, "r", encoding="latin-1") as file:
    email_content = file.read()

# Display email content
print(email_content)

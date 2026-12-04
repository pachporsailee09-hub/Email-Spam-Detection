import pandas as pd

custom_emails = [

    # HAM EMAILS
    ("Hello, please attend the meeting tomorrow.", "ham"),
    ("Your assignment submission is scheduled for Monday.", "ham"),
    ("Dear student, your practical examination will be held on Monday. Please bring your journal.", "ham"),
    ("The college library will remain open until 5 PM today.", "ham"),
    ("Your project review is scheduled for Friday.", "ham"),
    ("Please submit your completed practical journal to the department.", "ham"),
    ("The lecture has been postponed until tomorrow.", "ham"),
    ("Your attendance record has been updated.", "ham"),
    ("Dear students, the semester examination timetable is now available.", "ham"),
    ("Please attend the Python programming workshop at 10 AM.", "ham"),
    ("Your assignment has been received successfully.", "ham"),
    ("The internal examination results will be announced next week.", "ham"),
    ("Please bring your college identity card tomorrow.", "ham"),
    ("The computer laboratory will be unavailable today due to maintenance.", "ham"),
    ("Your project presentation will take place on Wednesday.", "ham"),
    ("The meeting minutes have been shared with all team members.", "ham"),
    ("Please review the attached notes before the next lecture.", "ham"),
    ("Your application for the internship has been received.", "ham"),
    ("The department has announced the new practical schedule.", "ham"),
    ("Thank you for attending today's training session.", "ham"),

    # SPAM EMAILS
    ("Congratulations! You have won a free prize. Claim now!", "spam"),
    ("You have won cash! Click here to claim your reward.", "spam"),
    ("You are today's lucky winner. Claim your lottery prize immediately.", "spam"),
    ("Get rich quickly with our guaranteed money-making scheme.", "spam"),
    ("Claim your free gift card before this offer expires.", "spam"),
    ("Your account has won a huge cash reward. Click the suspicious link to collect it.", "spam"),
    ("Earn thousands every day without doing any work. Join now!", "spam"),
    ("You have been selected for a free luxury holiday. Pay a small fee to claim.", "spam"),
    ("Urgent! Send your bank details to receive your reward.", "spam"),
    ("Limited offer! Get a free smartphone by clicking this link.", "spam"),
    ("Congratulations! You have been selected for an unclaimed lottery prize.", "spam"),
    ("Double your money in 24 hours with our secret investment plan.", "spam"),
    ("Your free shopping voucher is waiting. Claim it immediately.", "spam"),
    ("Act now! You are eligible for a guaranteed cash bonus.", "spam"),
    ("Send your password to verify your prize account.", "spam"),
    ("Win a brand new car by entering your personal details.", "spam"),
    ("Exclusive offer! Get thousands of rupees instantly.", "spam"),
    ("You have received a surprise reward. Pay processing charges to release it.", "spam"),
    ("Make unlimited money from home with no experience required. Join today!", "spam"),
    ("Final warning! Claim your free lottery winnings now.", "spam")
]

# Create DataFrame
data = pd.DataFrame(custom_emails, columns=["message", "label"])

# Save custom dataset
data.to_csv("dataset/custom_emails.csv", index=False)

print("Custom dataset created successfully!")
print("\nTotal custom emails:", len(data))
print("\nLabel distribution:")
print(data["label"].value_counts())

print("\nSaved to dataset/custom_emails.csv")
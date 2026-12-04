import joblib
import re

# Load trained model
model = joblib.load("model/logistic_regression.pkl")

# Load TF-IDF vectorizer
tfidf = joblib.load("model/tfidf_vectorizer.pkl")


# Clean email text (same as app.py)
def clean_text(text):

    text = text.lower()
    text = re.sub(r"http\S+|www\S+", "", text)
    text = re.sub(r"\S+@\S+", "", text)
    text = re.sub(r"\d+", "", text)
    text = re.sub(r"[^a-z\s]", "", text)
    text = re.sub(r"\s+", " ", text).strip()

    return text


# Test messages
messages = [
    "Hello, please attend the meeting tomorrow.",
    "Congratulations! You won a free prize. Claim now!",
    "Your assignment submission is scheduled for Monday.",
    "Dear student, Your practical examination will be held on Monday. Please bring your journal.",
    "You have won cash. Click here to claim your reward."
]


print("\nMODEL PREDICTIONS\n")

for message in messages:

    cleaned_message = clean_text(message)

    vector = tfidf.transform([cleaned_message])

    prediction = model.predict(vector)[0]

    print("Email:", message)
    print("Cleaned:", cleaned_message)
    print("Prediction:", prediction.upper())
    print("----------------------------")
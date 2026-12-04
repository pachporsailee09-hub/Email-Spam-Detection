
from flask import Flask, render_template, request
import joblib
import re

# Create Flask application
app = Flask(__name__)

# Load trained Machine Learning model
model = joblib.load("model/logistic_regression.pkl")

# Load TF-IDF vectorizer
tfidf = joblib.load("model/tfidf_vectorizer.pkl")


# Function to clean user email
def clean_text(text):

    text = text.lower()

    text = re.sub(r"http\S+|www\S+", "", text)

    text = re.sub(r"\S+@\S+", "", text)

    text = re.sub(r"\d+", "", text)

    text = re.sub(r"[^a-z\s]", "", text)

    text = re.sub(r"\s+", " ", text).strip()

    return text


# Home page
@app.route("/")
def home():

    return render_template("index.html")


# Prediction page
@app.route("/predict", methods=["POST"])
def predict():

    message = request.form["message"]

    if not message.strip():
        return render_template(
            "index.html",
            prediction="Please enter an email message."
        )

    # Clean email
    cleaned_message = clean_text(message)

    if not cleaned_message:
        return render_template(
            "index.html",
            prediction="Please enter a valid email message."
        )

    # Convert text into numbers
    vector = tfidf.transform([cleaned_message])

    # Predict email category
    result = model.predict(vector)[0]

    # Display result
    if result == "spam":
        prediction = "This email is SPAM!"
    else:
        prediction = "This email is HAM (Not Spam)!"

    return render_template(
        "index.html",
        prediction=prediction
    )


# Run Flask application
if __name__ == "__main__":

    app.run(debug=True)

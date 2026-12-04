import pandas as pd
import os
import joblib

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score


# Load cleaned dataset
data = pd.read_csv("dataset/cleaned_emails.csv")

# Separate messages and labels
X = data["message"]
y = data["label"]

# Split data BEFORE fitting TF-IDF
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Create TF-IDF vectorizer
tfidf = TfidfVectorizer(max_features=5000)

# Learn vocabulary only from training emails
X_train = tfidf.fit_transform(X_train)

# Transform testing emails using the same vocabulary
X_test = tfidf.transform(X_test)

# Create models
models = {
    "Naive Bayes": MultinomialNB(),
    "Logistic Regression": LogisticRegression(max_iter=1000)
}

# Create model folder
os.makedirs("model", exist_ok=True)

# Train and save models
for name, model in models.items():

    print("\nTraining:", name)

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    print("Accuracy:", round(accuracy * 100, 2), "%")

    filename = name.lower().replace(" ", "_") + ".pkl"

    joblib.dump(model, "model/" + filename)

# Save vectorizer
joblib.dump(tfidf, "model/tfidf_vectorizer.pkl")

print("\nTraining completed successfully!")
import pandas as pd
import joblib
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

# Load dataset
data = pd.read_csv("dataset/cleaned_emails.csv")

X = data["message"]
y = data["label"]

# Split the data in the same way as training
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Load the saved TF-IDF vectorizer
tfidf = joblib.load("model/tfidf_vectorizer.pkl")

# Transform test data
X_test = tfidf.transform(X_test)

# Load trained models
models = {
    "Naive Bayes": joblib.load("model/naive_bayes.pkl"),
    "Logistic Regression": joblib.load("model/logistic_regression.pkl")
}

# Evaluate both models
for name, model in models.items():

    print("\n==========", name, "==========")

    predictions = model.predict(X_test)

    print("Accuracy:",
          round(accuracy_score(y_test, predictions) * 100, 2), "%")

    print("Precision:",
          round(precision_score(y_test, predictions, pos_label="spam") * 100, 2), "%")

    print("Recall:",
          round(recall_score(y_test, predictions, pos_label="spam") * 100, 2), "%")

    print("F1 Score:",
          round(f1_score(y_test, predictions, pos_label="spam") * 100, 2), "%")

    print("\nClassification Report:")
    print(classification_report(y_test, predictions))

    # Confusion matrix
    cm = confusion_matrix(y_test, predictions, labels=["ham", "spam"])

    sns.heatmap(
        cm,
        annot=True,
        fmt="d",
        cmap="Blues",
        xticklabels=["Ham", "Spam"],
        yticklabels=["Ham", "Spam"]
    )

    plt.title(name + " Confusion Matrix")
    plt.xlabel("Predicted")
    plt.ylabel("Actual")
    plt.savefig("model/" + name.lower().replace(" ", "_") + "_confusion_matrix.png")
    plt.show()

print("\nEvaluation completed!")
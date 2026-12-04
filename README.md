Email Spam Detection Using Machine Learning

Project Overview

Email Spam Detection is a machine learning project developed using Python. It identifies whether an email message is legitimate (Ham) or unwanted (Spam).

The project uses Natural Language Processing (NLP) techniques and machine learning algorithms to classify email messages.

Objectives

- Detect spam and legitimate email messages.
- Apply text preprocessing techniques.
- Convert text into numerical features using TF-IDF.
- Train and compare machine learning models.
- Develop a web interface using Flask.

Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- TF-IDF Vectorizer
- Matplotlib
- Seaborn
- Flask
- HTML and CSS
- Joblib

Machine Learning Algorithms

1. Multinomial Naive Bayes
2. Logistic Regression

Dataset

The project uses the Apache SpamAssassin Public Corpus and an additional custom dataset containing 40 manually prepared sample emails.

The dataset files are not included in this repository. Obtain the original corpus from the Apache SpamAssassin public corpus and place the extracted files in the folder structure expected by the extraction script.

Project Features

- Email data extraction
- Text cleaning and preprocessing
- Exploratory Data Analysis
- TF-IDF feature extraction
- Spam and Ham classification
- Model evaluation
- Flask-based web application

Project Structure

- "app.py" – Flask web application
- "extract_emails.py" – Email extraction
- "preprocess.py" – Text preprocessing
- "eda.py" – Exploratory Data Analysis
- "train_model.py" – Model training
- "evaluate_model.py" – Model evaluation
- "templates/" – HTML templates
- "model/" – Saved machine learning models

How to Run the Project

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install the required libraries using "requirements.txt".
4. Obtain and prepare the dataset if you want to reproduce the training process.
5. Run the Flask application:

python app.py

6. Open "http://127.0.0.1:5000" in your browser.

Future Improvements

- Improve model performance.
- Add more training data.
- Improve the website interface.
- Integrate real-time email classification.

Author

BSc IT Student | 2027

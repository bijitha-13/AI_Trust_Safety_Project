
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report
)

# ============================================
# AI TRUST & SAFETY ENFORCEMENT PLATFORM
# PHASE 7 - RISK SCORING
# ============================================

# STEP 1: Load cleaned dataset

df = pd.read_csv("data/cleaned_comments.csv")

print("DATASET LOADED SUCCESSFULLY")

# STEP 2: Separate input and output

X = df["comment"]
y = df["label"]

# STEP 3: Split dataset

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# STEP 4: Convert comments into numerical features

vectorizer = TfidfVectorizer()

X_train_tfidf = vectorizer.fit_transform(X_train)
X_test_tfidf = vectorizer.transform(X_test)

print("\nTF-IDF CONVERSION COMPLETED")

# STEP 5: Train Logistic Regression model

model = LogisticRegression(max_iter=1000)

model.fit(X_train_tfidf, y_train)

print("\nMODEL TRAINING COMPLETED")

# STEP 5.1: Save trained model and TF-IDF vectorizer

joblib.dump(model, "data/trained_model.pkl")

joblib.dump(vectorizer, "data/tfidf_vectorizer.pkl")

print("\nMODEL AND VECTORIZER SAVED SUCCESSFULLY!")

# STEP 6: Predict comment categories

predictions = model.predict(X_test_tfidf)

probabilities = model.predict_proba(X_test_tfidf)


# STEP 6.1: MODEL EVALUATION

accuracy = accuracy_score(y_test, predictions)

precision = precision_score(
    y_test,
    predictions,
    average="weighted",
    zero_division=0
)

recall = recall_score(
    y_test,
    predictions,
    average="weighted",
    zero_division=0
)

f1 = f1_score(
    y_test,
    predictions,
    average="weighted",
    zero_division=0
)

print("\nMODEL EVALUATION RESULTS")

print("Accuracy:", round(accuracy, 4))
print("Precision:", round(precision, 4))
print("Recall:", round(recall, 4))
print("F1 Score:", round(f1, 4))

print("\nCLASSIFICATION REPORT")

print(classification_report(
    y_test,
    predictions,
    zero_division=0
))


# STEP 6.2: SAVE MODEL EVALUATION RESULTS

evaluation_results = pd.DataFrame({
    "Metric": [
        "Accuracy",
        "Precision",
        "Recall",
        "F1 Score"
    ],
    "Score": [
        accuracy,
        precision,
        recall,
        f1
    ]
})

evaluation_results.to_csv(
    "data/model_evaluation_results.csv",
    index=False
)

print("\nMODEL EVALUATION RESULTS SAVED!")
print("File: data/model_evaluation_results.csv")


# STEP 7: Define risk weights

risk_weights = {
    "Normal": 0,
    "Spam": 40,
    "Scam": 80,
    "Harmful": 100
}

# STEP 8: Calculate probability-based risk score

risk_scores = []

for probability_row in probabilities:

    risk_score = 0

    for index, category in enumerate(model.classes_):

        risk_score += (
            probability_row[index] * risk_weights[category]
        )

    risk_scores.append(round(risk_score, 2))

# STEP 9: Define risk levels


def get_risk_level(score):

    if not isinstance(score, (int, float)) or isinstance(score, bool):
        raise ValueError("Risk score must be a number.")

    if not 0 <= score <= 100:
        raise ValueError("Risk score must be between 0 and 100.")

    if score < 20:
        return "Low"

    elif score < 50:
        return "Medium"

    elif score < 80:
        return "High"

    else:
        return "Critical"


# STEP 10: Create results DataFrame

results = pd.DataFrame({
    "comment": X_test.values,
    "actual_label": y_test.values,
    "predicted_label": predictions,
    "risk_score": risk_scores
})

results["risk_level"] = results["risk_score"].apply(
    get_risk_level
)

# STEP 11: Display results

print("\nAI RISK SCORING RESULTS:")

print(results)

# STEP 12: Display risk distribution

print("\nRISK LEVEL DISTRIBUTION:")

print(results["risk_level"].value_counts())

# STEP 13: Save results

results.to_csv(
    "data/risk_scoring_results.csv",
    index=False
)

print("\nRISK SCORING COMPLETED!")

print("\nRESULTS SAVED TO data/risk_scoring_results.csv")

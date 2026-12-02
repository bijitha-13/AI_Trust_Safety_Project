
# ============================================
# AI TRUST & SAFETY ENFORCEMENT PLATFORM
# MODEL EVALUATION AND IMPROVEMENT
# ============================================

import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer

from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)

# STEP 1: Load cleaned dataset

df = pd.read_csv("data/cleaned_comments.csv")

print("DATASET LOADED SUCCESSFULLY")

print("\nCATEGORY DISTRIBUTION:")
print(df["label"].value_counts())

# STEP 2: Separate input and output

X = df["comment"].astype(str)
y = df["label"]

# STEP 3: Split dataset

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("\nTRAINING DATA:", len(X_train))
print("TESTING DATA:", len(X_test))

# STEP 4: Convert text into numerical features

vectorizer = TfidfVectorizer()

X_train_tfidf = vectorizer.fit_transform(X_train)

X_test_tfidf = vectorizer.transform(X_test)

print("\nTF-IDF CONVERSION COMPLETED")

# STEP 5: Create machine learning models

models = {

    "Logistic Regression": LogisticRegression(
        max_iter=1000
    ),

    "Naive Bayes": MultinomialNB()

}

# STEP 6: Train and evaluate models

evaluation_results = []

for model_name, model in models.items():

    print("\n================================")
    print(model_name)
    print("================================")

    # Train model

    model.fit(X_train_tfidf, y_train)

    print("\nMODEL TRAINING COMPLETED")

    # Predict test comments

    predictions = model.predict(X_test_tfidf)

    # Calculate evaluation metrics

    accuracy = accuracy_score(
        y_test,
        predictions
    )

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

    print("\nMODEL PERFORMANCE:")

    print("Accuracy:", round(accuracy, 4))

    print("Precision:", round(precision, 4))

    print("Recall:", round(recall, 4))

    print("F1 Score:", round(f1, 4))

    # Classification report

    print("\nCLASSIFICATION REPORT:")

    print(
        classification_report(
            y_test,
            predictions,
            zero_division=0
        )
    )

    # Confusion matrix

    print("\nCONFUSION MATRIX:")

    cm = confusion_matrix(
        y_test,
        predictions,
        labels=["Normal", "Scam", "Harmful", "Spam"]
    )

    print(cm)

    # Save evaluation results

    evaluation_results.append({

        "Model": model_name,

        "Accuracy": accuracy,

        "Precision": precision,

        "Recall": recall,

        "F1 Score": f1

    })

# STEP 7: Compare both models

results_df = pd.DataFrame(evaluation_results)

print("\n================================")
print("MACHINE LEARNING MODEL COMPARISON")
print("================================")

print(results_df)

# STEP 8: Identify best model by F1 score

best_model = results_df.loc[
    results_df["F1 Score"].idxmax()
]

print("\nBEST MODEL BASED ON F1 SCORE:")

print(best_model["Model"])

# STEP 9: Save evaluation results

results_df.to_csv(
    "data/model_evaluation_results.csv",
    index=False
)

print("\nEVALUATION RESULTS SAVED SUCCESSFULLY!")

print("File: data/model_evaluation_results.csv")

print("\nMODEL EVALUATION COMPLETED!")

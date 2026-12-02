
import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# ============================================
# AI TRUST & SAFETY ENFORCEMENT PLATFORM
# PHASE 7 - EXPLAINABLE AI
# ============================================

# STEP 1: Load dataset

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

# STEP 4: Convert text into numerical features

vectorizer = TfidfVectorizer()

X_train_tfidf = vectorizer.fit_transform(X_train)
X_test_tfidf = vectorizer.transform(X_test)

feature_names = vectorizer.get_feature_names_out()

print("\nTF-IDF CONVERSION COMPLETED")

# STEP 5: Train Logistic Regression

model = LogisticRegression(max_iter=1000)

model.fit(X_train_tfidf, y_train)

print("\nMODEL TRAINING COMPLETED")

# STEP 6: Predict categories

predictions = model.predict(X_test_tfidf)

# STEP 7: Explain predictions using model coefficients

explanations = []

for i in range(len(X_test)):

    predicted_label = predictions[i]

    # Find the predicted category's coefficient row
    class_index = list(model.classes_).index(predicted_label)

    # Calculate each word's contribution
    contributions = (
        X_test_tfidf[i].toarray()[0]
        * model.coef_[class_index]
    )

    # Select words with positive contributions
    positive_indices = np.where(contributions > 0)[0]

    # Sort words by contribution
    top_indices = positive_indices[
        np.argsort(contributions[positive_indices])[::-1]
    ][:5]

    important_words = [
        feature_names[index]
        for index in top_indices
    ]

    explanations.append(", ".join(important_words))

# STEP 8: Create results DataFrame

results = pd.DataFrame({
    "comment": X_test.values,
    "actual_label": y_test.values,
    "predicted_label": predictions,
    "important_words": explanations
})

# STEP 9: Display explanations

print("\nEXPLAINABLE AI RESULTS:")

print(results.to_string(index=False))

# STEP 10: Save results

results.to_csv(
    "data/explainable_ai_results.csv",
    index=False
)

print("\nEXPLAINABLE AI COMPLETED!")

print("\nRESULTS SAVED SUCCESSFULLY!")

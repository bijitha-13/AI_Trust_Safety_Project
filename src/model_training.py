
# ============================================
# AI TRUST & SAFETY ENFORCEMENT PLATFORM
# PHASE 5 - MACHINE LEARNING
# ============================================

import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.metrics import classification_report
from sklearn.metrics import confusion_matrix
from sklearn.naive_bayes import MultinomialNB

# STEP 1: Load cleaned dataset

df = pd.read_csv("data/cleaned_comments.csv")
print("\nCATEGORY DISTRIBUTION:")
print(df["label"].value_counts()) 

print("DATASET LOADED SUCCESSFULLY")
print(df.head())

# STEP 2: Separate input and output

X = df["comment"]
y = df["label"]

print("\nINPUT COMMENTS:")
print(X.head())

print("\nOUTPUT LABELS:")
print(y.head())

# STEP 3: Split training and testing data

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("\nTRAINING DATA SIZE:", len(X_train))
print("TESTING DATA SIZE:", len(X_test))

# STEP 4: Convert text into numerical features

vectorizer = TfidfVectorizer()

X_train_tfidf = vectorizer.fit_transform(X_train)

X_test_tfidf = vectorizer.transform(X_test)

print("\nTF-IDF CONVERSION COMPLETED")

# STEP 5: Create machine learning model

model = LogisticRegression(max_iter=1000)

# STEP 6: Train the model

model.fit(X_train_tfidf, y_train)

print("\nMODEL TRAINING COMPLETED!")

# STEP 7: Make predictions

y_pred = model.predict(X_test_tfidf)

print("\nPREDICTED LABELS:")
print(y_pred)

# STEP 8: Evaluate the model

accuracy = accuracy_score(y_test, y_pred)

print("\nMODEL ACCURACY:", accuracy)

print("\nCLASSIFICATION REPORT:")
print(classification_report(y_test, y_pred, zero_division=0))

print("\nCONFUSION MATRIX:")
print(confusion_matrix(y_test, y_pred))

print("\nMACHINE LEARNING COMPLETED!")

# ============================================
# NAIVE BAYES MODEL
# ============================================

# STEP 9: Create Naive Bayes model

nb_model = MultinomialNB()

# STEP 10: Train Naive Bayes model

nb_model.fit(X_train_tfidf, y_train)

print("\nNAIVE BAYES TRAINING COMPLETED!")

# STEP 11: Make predictions

nb_predictions = nb_model.predict(X_test_tfidf)

print("\nNAIVE BAYES PREDICTIONS:")
print(nb_predictions)

# STEP 12: Evaluate Naive Bayes

nb_accuracy = accuracy_score(y_test, nb_predictions)

print("\nNAIVE BAYES ACCURACY:", nb_accuracy)

print("\nNAIVE BAYES CLASSIFICATION REPORT:")
print(classification_report(y_test, nb_predictions, zero_division=0))

print("\nNAIVE BAYES CONFUSION MATRIX:")
print(confusion_matrix(y_test, nb_predictions))

# ============================================
# FINAL STATUS
# ============================================

print("\nBOTH MACHINE LEARNING MODELS EXECUTED!")

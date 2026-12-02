
import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import IsolationForest

# 1. Load cleaned dataset
df = pd.read_csv("data/cleaned_comments.csv")

print("DATASET LOADED SUCCESSFULLY")
print(df.head())

# 2. Convert comments into numerical features
vectorizer = TfidfVectorizer()

X = vectorizer.fit_transform(df["comment"])

print("\nTF-IDF CONVERSION COMPLETED")

# 3. Create Isolation Forest model
model = IsolationForest(
    contamination=0.10,
    random_state=42
)

# 4. Train the model and detect anomalies
predictions = model.fit_predict(X)

print("\nISOLATION FOREST EXECUTED")

# 5. Assign anomaly results
df["anomaly_status"] = predictions

# 6. Convert numerical results into readable labels
df["activity_status"] = df["anomaly_status"].map({
    1: "Normal Activity",
    -1: "Anomaly Detected"
})

# 7. Get anomaly scores
df["anomaly_score"] = model.decision_function(X)

# 8. Display results
print("\nANOMALY DETECTION RESULTS:")
print(df[[
    "comment",
    "label",
    "activity_status",
    "anomaly_score"
]])

# 9. Display anomaly distribution
print("\nANOMALY DISTRIBUTION:")
print(df["activity_status"].value_counts())

# 10. Compare detected anomalies with actual labels
print("\nANOMALY CATEGORY DISTRIBUTION:")
print(pd.crosstab(df["activity_status"], df["label"]))

# 11. Save results
df.to_csv("data/isolation_forest_results.csv", index=False)

print("\nISOLATION FOREST RESULTS SAVED SUCCESSFULLY!")

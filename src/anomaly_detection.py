
import pandas as pd

# 1. Load cleaned dataset
df = pd.read_csv("data/cleaned_comments.csv")

print("DATASET LOADED SUCCESSFULLY")
print(df.head())

# 2. Identify normal and abnormal comments

def detect_activity(label):

    if label == "Normal":
        return "Normal Activity"

    else:
        return "Abnormal Activity"

# 3. Apply anomaly detection
df["activity_status"] = df["label"].apply(detect_activity)

# 4. Display results
print("\nANOMALY DETECTION RESULTS:")
print(df[["comment", "label", "activity_status"]])

# 5. Count normal and abnormal activities
print("\nACTIVITY DISTRIBUTION:")
print(df["activity_status"].value_counts())

# 6. Save results
df.to_csv("data/anomaly_detection_results.csv", index=False)

print("\nANOMALY DETECTION COMPLETED!")

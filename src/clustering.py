
import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans

# 1. Load cleaned dataset
df = pd.read_csv("data/cleaned_comments.csv")

print("DATASET LOADED SUCCESSFULLY")
print(df.head())

# 2. Convert comments into numerical features
vectorizer = TfidfVectorizer()

X = vectorizer.fit_transform(df["comment"])

print("\nTF-IDF CONVERSION COMPLETED")

# 3. Create K-Means clustering model
kmeans = KMeans(
    n_clusters=4,
    random_state=42,
    n_init=10
)

# 4. Train clustering model
kmeans.fit(X)

print("\nK-MEANS CLUSTERING COMPLETED")

# 5. Assign cluster numbers
df["cluster"] = kmeans.labels_

# 6. Display clustering results
print("\nCLUSTERING RESULTS:")
print(df[["comment", "label", "cluster"]])

# 7. Display cluster distribution
print("\nCLUSTER DISTRIBUTION:")
print(df["cluster"].value_counts().sort_index())

# 8. Display actual labels in each cluster
print("\nCLUSTER CATEGORY DISTRIBUTION:")
print(pd.crosstab(df["cluster"], df["label"]))

# 9. Save results
df.to_csv("data/clustering_results.csv", index=False)

print("\nCLUSTERING RESULTS SAVED SUCCESSFULLY!")

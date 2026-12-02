
import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# STEP 1: READ THE DATASET
# ==========================================

df = pd.read_csv("data/comments.csv")

print("\nFIRST FIVE RECORDS:")
print(df.head())


# ==========================================
# STEP 2: DISPLAY LAST FIVE RECORDS
# ==========================================

print("\nLAST FIVE RECORDS:")
print(df.tail())


# ==========================================
# STEP 3: DISPLAY DATASET SHAPE
# ==========================================

print("\nDATASET SHAPE:")
print(df.shape)

print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])


# ==========================================
# STEP 4: DISPLAY DATASET INFORMATION
# ==========================================

print("\nDATASET INFORMATION:")
df.info()


# ==========================================
# STEP 5: DISPLAY STATISTICAL INFORMATION
# ==========================================

print("\nSTATISTICAL DESCRIPTION:")
print(df.describe())


# ==========================================
# STEP 6: CATEGORY DISTRIBUTION
# ==========================================

print("\nCATEGORY DISTRIBUTION:")
print(df["label"].value_counts())


# ==========================================
# STEP 7: FIND MISSING VALUES
# ==========================================

print("\nMISSING VALUES:")
print(df.isnull().sum())


# ==========================================
# STEP 8: FIND DUPLICATE RECORDS
# ==========================================

print("\nDUPLICATE RECORDS:")
print(df.duplicated().sum())


# ==========================================
# STEP 9: FILTER SCAM COMMENTS
# ==========================================

scam_comments = df[df["label"] == "Scam"]

print("\nSUSPICIOUS SCAM COMMENTS:")
print(scam_comments)


# ==========================================
# STEP 10: FILTER HARMFUL COMMENTS
# ==========================================

harmful_comments = df[df["label"] == "Harmful"]

print("\nHARMFUL COMMENTS:")
print(harmful_comments)


# ==========================================
# STEP 11: COUNT TOTAL COMMENTS
# ==========================================

print("\nTOTAL COMMENTS:")
print(len(df))


# ==========================================
# STEP 12: SORT COMMENTS
# ==========================================

# Ascending order
sorted_data = df.sort_values(
    by="label",
    ascending=True
)

print("\nSORTED COMMENTS - ASCENDING:")
print(sorted_data)


# Descending order
sorted_data_desc = df.sort_values(
    by="label",
    ascending=False
)

print("\nSORTED COMMENTS - DESCENDING:")
print(sorted_data_desc)


# ==========================================
# STEP 13: GROUP COMMENTS BY CATEGORY
# ==========================================

grouped_data = df.groupby("label")

print("\nGROUPED CATEGORY COUNT:")
print(grouped_data.size())


# ==========================================
# STEP 14: FILTER SUSPICIOUS COMMENTS
# ==========================================

suspicious = df[
    (df["label"] == "Scam") |
    (df["label"] == "Harmful")
]

print("\nALL SUSPICIOUS COMMENTS:")
print(suspicious)


# ==========================================
# STEP 15: FILTER NORMAL COMMENTS
# ==========================================

normal = df[df["label"] == "Normal"]

print("\nNORMAL COMMENTS:")
print(normal)


# ==========================================
# STEP 16: CATEGORY COUNTS
# ==========================================

category_counts = df["label"].value_counts()

print("\nCATEGORY COUNTS:")
print(category_counts)

print("\nTOTAL CATEGORY COUNT:")
print(category_counts.sum())


# ==========================================
# STEP 17: CREATE DONUT CHART
# ==========================================

# Category-specific color mapping
color_map = {
    "Normal": "#3987F5",
    "Scam": "#F59E0B",
    "Harmful": "#E34F75",
    "Spam": "#16B88A"
}

# Match colors with actual category names
colors = [
    color_map[category]
    for category in category_counts.index
]

# Create chart
fig, ax = plt.subplots(figsize=(9, 7))

wedges, texts, autotexts = ax.pie(
    category_counts,
    labels=category_counts.index,
    autopct="%1.1f%%",
    startangle=90,
    colors=colors,
    pctdistance=0.78,
    wedgeprops={
        "width": 0.38,
        "edgecolor": "white",
        "linewidth": 3
    }
)


# ==========================================
# STEP 18: DISPLAY TOTAL IN CHART CENTER
# ==========================================

total = category_counts.sum()

ax.text(
    0,
    0,
    f"{total}\nTotal Comments",
    ha="center",
    va="center",
    fontsize=15,
    fontweight="bold"
)


# ==========================================
# STEP 19: ADD CHART TITLE
# ==========================================

ax.set_title(
    "AI Security - Trust & Safety Analytics",
    fontsize=16,
    fontweight="bold",
    pad=20
)


# ==========================================
# STEP 20: FORMAT PERCENTAGE LABELS
# ==========================================

for text in autotexts:
    text.set_fontweight("bold")
    text.set_fontsize(10)


# ==========================================
# STEP 21: DISPLAY CHART
# ==========================================

plt.tight_layout()
plt.show()


# ==========================================
# FINAL MESSAGE
# ==========================================

print("\n================================")
print("DATA EXPLORATION COMPLETED!")
print("================================")

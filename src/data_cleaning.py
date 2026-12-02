
import pandas as pd
import re

# STEP 1: Load original dataset
df = pd.read_csv("data/comments.csv")

print("ORIGINAL DATASET")
print(df.head())

# STEP 2: Check dataset information
print("\nDATASET INFORMATION")
print(df.info())

# STEP 3: Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# STEP 4: Check duplicate records
print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())

# STEP 5: Remove completely empty rows
df = df.dropna(how="all").copy()

# STEP 6: Remove rows with missing labels
df = df.dropna(subset=["label"]).copy()

# STEP 7: Clean comment text
def clean_text(text):

    text = str(text)

    # Remove leading and trailing spaces
    text = text.strip()

    # Replace multiple spaces with one space
    text = re.sub(r"\s+", " ", text)

    return text

df["comment"] = df["comment"].apply(clean_text)

# STEP 8: Remove empty comments
df = df[df["comment"].str.strip() != ""].copy()

# STEP 9: Remove exact duplicate records
df = df.drop_duplicates().copy()

# STEP 10: Display cleaned dataset
print("\nCLEANED DATASET")
print(df.head())

print("\nMISSING VALUES AFTER CLEANING")
print(df.isnull().sum())

print("\nDUPLICATES AFTER CLEANING")
print(df.duplicated().sum())

# STEP 11: Save cleaned dataset
df.to_csv("data/cleaned_comments.csv", index=False)

print("\nDATA CLEANING COMPLETED!")
print("Cleaned dataset saved successfully.")

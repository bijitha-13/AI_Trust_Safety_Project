
# ==============================================
# AI-POWERED TRUST & SAFETY ENFORCEMENT PLATFORM
# PHASE 4.2 - NLP PREPROCESSING
# ==============================================

import pandas as pd
import nltk
import re

from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
from sklearn.feature_extraction.text import TfidfVectorizer


# ==============================================
# STEP 1: DOWNLOAD REQUIRED NLTK RESOURCES
# ==============================================

nltk.download("punkt", quiet=True)
nltk.download("punkt_tab", quiet=True)
nltk.download("stopwords", quiet=True)


# ==============================================
# STEP 2: LOAD CLEANED DATASET
# ==============================================

df = pd.read_csv("data/cleaned_comments.csv")

print("\nORIGINAL CLEANED DATASET")
print(df.head())


# ==============================================
# STEP 3: TOKENIZATION
# ==============================================

def tokenize_text(text):

    tokens = word_tokenize(str(text))

    return tokens


df["tokens"] = df["comment"].apply(tokenize_text)

print("\nTOKENIZATION RESULTS")
print(df[["comment", "tokens"]].head())


# ==============================================
# STEP 4: STOP WORD REMOVAL
# ==============================================

stop_words = set(stopwords.words("english"))

# Preserve negation words because they can change meaning
stop_words = stop_words - {"not", "no", "nor"}

def remove_stopwords(tokens):

    filtered_words = [
        word for word in tokens
        if word.isalpha() and word not in stop_words
    ]

    return filtered_words


df["filtered_tokens"] = df["tokens"].apply(remove_stopwords)

print("\nAFTER STOP WORD REMOVAL")
print(df[["comment", "filtered_tokens"]].head())


# ==============================================
# STEP 5: STEMMING
# ==============================================

stemmer = PorterStemmer()

def stemming_text(tokens):

    stemmed_words = [
        stemmer.stem(word)
        for word in tokens
    ]

    return stemmed_words


df["stemmed_tokens"] = df["filtered_tokens"].apply(stemming_text)

print("\nAFTER STEMMING")
print(df[["comment", "stemmed_tokens"]].head())


# ==============================================
# STEP 6: PREPARE TEXT FOR TF-IDF
# ==============================================

df["processed_text"] = df["stemmed_tokens"].apply(
    lambda tokens: " ".join(tokens)
)

print("\nPROCESSED TEXT")
print(df[["comment", "processed_text"]].head())


# ==============================================
# STEP 7: TF-IDF VECTORIZATION
# ==============================================

tfidf = TfidfVectorizer()

tfidf_matrix = tfidf.fit_transform(df["processed_text"])

tfidf_df = pd.DataFrame(
    tfidf_matrix.toarray(),
    columns=tfidf.get_feature_names_out()
)

print("\nTF-IDF FEATURE MATRIX")
print(tfidf_df.head())


# ==============================================
# STEP 8: DISPLAY DATASET INFORMATION
# ==============================================

print("\nDATASET SHAPE:", df.shape)

print("TOTAL COMMENTS:", len(df))

print("TOTAL UNIQUE WORD FEATURES:", len(tfidf.get_feature_names_out()))


# ==============================================
# STEP 9: SAVE NLP OUTPUTS
# ==============================================

df.to_csv("data/nlp_processed_comments.csv", index=False)

tfidf_df.to_csv("data/tfidf_features.csv", index=False)

print("\nNLP PREPROCESSING COMPLETED!")
print("Processed comments saved successfully!")
print("TF-IDF features saved successfully!")

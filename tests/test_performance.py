
import time
import joblib

# Load model and vectorizer
model = joblib.load("data/trained_model.pkl")
vectorizer = joblib.load("data/tfidf_vectorizer.pkl")

# Create 100 sample comments
comments = [
    "You won a free smartphone. Click here!",
    "Your bank account needs urgent verification.",
    "Great explanation of this topic.",
    "Subscribe now and follow my channel."
] * 25

# Convert comments using TF-IDF
comments_tfidf = vectorizer.transform(comments)

# Measure prediction time for 100 comments
start_time = time.perf_counter()

predictions = model.predict(comments_tfidf)

end_time = time.perf_counter()

total_time = end_time - start_time

average_time = total_time / len(comments)

print("\nMULTIPLE COMMENT PERFORMANCE TEST")

print("Total comments:", len(comments))
print("Total prediction time:", round(total_time, 6), "seconds")
print("Average prediction time:", round(average_time, 6), "seconds")
print("Total predictions:", len(predictions))

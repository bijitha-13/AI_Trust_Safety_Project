
import sqlite3

# STEP 1: Connect to database

connection = sqlite3.connect("database/trust_safety.db")

print("DATABASE CONNECTED SUCCESSFULLY")

# STEP 2: Create cursor

cursor = connection.cursor()

# STEP 3: Insert investigation records

investigations = [
    (
        "You won a lottery. Click here to claim money.",
        "Scam",
        85.5,
        "Critical",
        "Open"
    ),
    (
        "Beautiful video, keep it up!",
        "Normal",
        5.2,
        "Low",
        "Open"
    ),
    (
        "Subscribe now and get free rewards.",
        "Spam",
        45.0,
        "Medium",
        "Under Review"
    )
]

cursor.executemany("""
INSERT INTO investigations
(comment, predicted_category, risk_score, risk_level, case_status)
VALUES (?, ?, ?, ?, ?)
""", investigations)

# STEP 4: Save records

connection.commit()

print("INVESTIGATION RECORDS INSERTED SUCCESSFULLY")

# STEP 5: Close connection

connection.close()

print("DATABASE CONNECTION CLOSED")

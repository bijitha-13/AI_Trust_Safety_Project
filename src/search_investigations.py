
import sqlite3

# STEP 1: Connect to database

connection = sqlite3.connect("database/trust_safety.db")

print("DATABASE CONNECTED SUCCESSFULLY")

# STEP 2: Create cursor

cursor = connection.cursor()

# STEP 3: Search for Scam investigations

category = "Scam"

cursor.execute("""
SELECT * FROM investigations
WHERE predicted_category = ?
""", (category,))

# STEP 4: Retrieve matching records

records = cursor.fetchall()

# STEP 5: Display results

print("\nSCAM INVESTIGATION RECORDS")
print("==========================")

for record in records:
    print("\nCase ID:", record[0])
    print("Comment:", record[1])
    print("Category:", record[2])
    print("Risk Score:", record[3])
    print("Risk Level:", record[4])
    print("Case Status:", record[5])

print("\nTotal Scam Cases:", len(records))

# STEP 6: Close connection

connection.close()

print("\nDATABASE CONNECTION CLOSED")


import sqlite3

# STEP 1: Connect to database

connection = sqlite3.connect("database/trust_safety.db")

print("DATABASE CONNECTED SUCCESSFULLY")

# STEP 2: Create cursor

cursor = connection.cursor()

# STEP 3: Retrieve all investigation records

cursor.execute("""
SELECT * FROM investigations
""")

# STEP 4: Fetch all records

records = cursor.fetchall()

# STEP 5: Display records

print("\nALL INVESTIGATION RECORDS")
print("==========================")

for record in records:
    print("\nCase ID:", record[0])
    print("Comment:", record[1])
    print("Predicted Category:", record[2])
    print("Risk Score:", record[3])
    print("Risk Level:", record[4])
    print("Case Status:", record[5])

# STEP 6: Close database connection

connection.close()

print("\nDATABASE CONNECTION CLOSED")

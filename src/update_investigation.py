
import sqlite3

# STEP 1: Connect to database

connection = sqlite3.connect("database/trust_safety.db")

print("DATABASE CONNECTED SUCCESSFULLY")

# STEP 2: Create cursor

cursor = connection.cursor()

# STEP 3: Select the case ID to update

case_id = 1

# STEP 4: Update investigation status

new_status = "Under Review"

cursor.execute("""
UPDATE investigations
SET case_status = ?
WHERE case_id = ?
""", (new_status, case_id))

# STEP 5: Save changes

connection.commit()

print("INVESTIGATION STATUS UPDATED")

# STEP 6: Display updated record

cursor.execute("""
SELECT * FROM investigations
WHERE case_id = ?
""", (case_id,))

record = cursor.fetchone()

if record:
    print("\nUPDATED INVESTIGATION")
    print("Case ID:", record[0])
    print("Comment:", record[1])
    print("Category:", record[2])
    print("Risk Score:", record[3])
    print("Risk Level:", record[4])
    print("Case Status:", record[5])
else:
    print("CASE NOT FOUND")

# STEP 7: Close connection

connection.close()

print("\nDATABASE CONNECTION CLOSED")


import sqlite3

# STEP 1: Connect to database

connection = sqlite3.connect("database/trust_safety.db")

print("DATABASE CONNECTED SUCCESSFULLY")

# STEP 2: Create cursor

cursor = connection.cursor()

# STEP 3: Select the case ID to delete

case_id = 3

# STEP 4: Delete investigation record

cursor.execute("""
DELETE FROM investigations
WHERE case_id = ?
""", (case_id,))

# STEP 5: Save changes

connection.commit()

# STEP 6: Check whether record was deleted

if cursor.rowcount > 0:
    print("INVESTIGATION RECORD DELETED SUCCESSFULLY")
else:
    print("CASE ID NOT FOUND")

# STEP 7: Close connection

connection.close()

print("DATABASE CONNECTION CLOSED")

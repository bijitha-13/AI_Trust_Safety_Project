import sqlite3

connection = sqlite3.connect("database/trust_safety.db")

cursor = connection.cursor()

try:

    # Enable foreign key validation
    cursor.execute("PRAGMA foreign_keys = ON")

    # Start transaction
    cursor.execute("BEGIN")

    # First insert: valid investigation
    cursor.execute("""
        INSERT INTO investigation_notes (case_id, note)
        VALUES (?, ?)
    """, (1, "Testing rollback: Valid note"))

    print("First note inserted successfully!")

    # Second insert: invalid investigation ID
    cursor.execute("""
        INSERT INTO investigation_notes (case_id, note)
        VALUES (?, ?)
    """, (9999, "Testing rollback: Invalid note"))

    connection.commit()

    print("Transaction completed successfully!")

except sqlite3.Error as error:

    connection.rollback()

    print("Database error detected!")
    print("Error:", error)
    print("ROLLBACK executed. Changes were undone.")

finally:

    connection.close()
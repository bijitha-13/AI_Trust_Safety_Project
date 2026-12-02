import sqlite3

connection = sqlite3.connect("database/trust_safety.db")

cursor = connection.cursor()

try:

    # Enable foreign key validation
    cursor.execute("PRAGMA foreign_keys = ON")

    # Start transaction
    cursor.execute("BEGIN")

    # Insert first note
    cursor.execute("""
        INSERT INTO investigation_notes (case_id, note)
        VALUES (?, ?)
    """, (1, "Transaction test: First analyst note"))

    # Insert second note
    cursor.execute("""
        INSERT INTO investigation_notes (case_id, note)
        VALUES (?, ?)
    """, (4, "Transaction test: Second analyst note"))

    # Save all changes
    connection.commit()

    print("Transaction completed successfully!")

except sqlite3.Error as error:

    # Undo changes if an error occurs
    connection.rollback()

    print("Transaction failed!")
    print("Error:", error)

finally:

    connection.close()
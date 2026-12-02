import sqlite3

connection = sqlite3.connect("database/trust_safety.db")

cursor = connection.cursor()

# Enable foreign key validation
cursor.execute("PRAGMA foreign_keys = ON")

# Insert investigation notes
notes = [
    (1, "Suspicious lottery message detected."),
    (1, "Message contains a potential financial scam."),
    (4, "Suspicious reward language identified.")
]

cursor.executemany("""
INSERT INTO investigation_notes (case_id, note)
VALUES (?, ?)
""", notes)

connection.commit()

connection.close()

print("Investigation notes inserted successfully!")
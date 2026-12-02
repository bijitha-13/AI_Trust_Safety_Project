import sqlite3

connection = sqlite3.connect("database/trust_safety.db")

cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS investigation_notes (

    note_id INTEGER PRIMARY KEY AUTOINCREMENT,

    case_id INTEGER NOT NULL,

    note TEXT NOT NULL,

    FOREIGN KEY (case_id)
    REFERENCES investigations(case_id)

)
""")

connection.commit()

connection.close()

print("Investigation notes table created successfully!")
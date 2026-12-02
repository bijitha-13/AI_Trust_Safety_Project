import sqlite3

connection = sqlite3.connect("database/trust_safety.db")

cursor = connection.cursor()

# Retrieve all investigations, including those without notes

cursor.execute("""
SELECT
    investigations.case_id,
    investigations.comment,
    investigations.predicted_category,
    investigation_notes.note

FROM investigations

LEFT JOIN investigation_notes

ON investigations.case_id = investigation_notes.case_id
""")

records = cursor.fetchall()

print("\nALL INVESTIGATIONS WITH ANALYST NOTES")
print("=" * 60)

for record in records:

    print("Case ID:", record[0])
    print("Comment:", record[1])
    print("Category:", record[2])
    print("Analyst Note:", record[3])
    print("-" * 60)

connection.close()
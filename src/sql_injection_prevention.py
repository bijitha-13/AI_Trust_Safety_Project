import sqlite3

connection = sqlite3.connect("database/trust_safety.db")

cursor = connection.cursor()

keyword = input("Enter a search keyword: ")

cursor.execute("""
SELECT case_id, comment, predicted_category
FROM investigations
WHERE comment LIKE ?
""", ('%' + keyword + '%',))

records = cursor.fetchall()

print("\nSEARCH RESULTS")
print("=" * 50)

for record in records:

    print("Case ID:", record[0])
    print("Comment:", record[1])
    print("Category:", record[2])
    print("-" * 50)

connection.close()
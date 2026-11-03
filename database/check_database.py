import sqlite3

connection = sqlite3.connect("database/heart_disease.db")
cursor = connection.cursor()

# Check available tables
cursor.execute("""
    SELECT name FROM sqlite_master
    WHERE type='table';
""")

print("Tables:")
print(cursor.fetchall())

# Fetch prediction history
cursor.execute("SELECT * FROM prediction_history")

records = cursor.fetchall()

print("\nPrediction History:")
for record in records:
    print(record)

print("\nTotal Records:", len(records))

connection.close()
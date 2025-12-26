import sqlite3

conn = sqlite3.connect('lb7.db')
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL,
        age INTEGER NOT NULL
    )
''')

users = [
    ('Max', 20),
    ('Vetal', 20),
    ('Dep', 99)
]

cursor.executemany(
    "INSERT INTO users (username, age) VALUES (?, ?)",
    users
)

cursor.execute("SELECT * FROM users")
print("All users:")
for row in cursor.fetchall():
    print(row)

cursor.execute("SELECT * FROM users WHERE id = 2")
user = cursor.fetchone()
print(f"\nUser with ID=2: {user}")

cursor.execute("DELETE FROM users WHERE id = 1")
print(f"\nDeleted user with ID=1")

cursor.execute("SELECT * FROM users")
print("\nRemaining users:")
for row in cursor.fetchall():
    print(row)

conn.commit()
conn.close()
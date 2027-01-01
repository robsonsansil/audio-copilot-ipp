from database.database_manager import DatabaseManager

db = DatabaseManager()

db.connect()

rows = db.fetchall("""
    SELECT name
    FROM sqlite_master
    WHERE type='table'
""")

for row in rows:
    print(row["name"])

db.disconnect()




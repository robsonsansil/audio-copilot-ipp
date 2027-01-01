from database import DatabaseManager

db = DatabaseManager()

print(db.connected)

db.connect()

print(db.connected)

db.disconnect()

print(db.connected)




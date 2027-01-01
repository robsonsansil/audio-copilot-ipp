from database.database_manager import DatabaseManager

db = DatabaseManager()

db.connect()

print(db.connected)

db.disconnect()

print(db.connected)




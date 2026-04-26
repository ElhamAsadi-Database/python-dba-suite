
from src.connection.db_connection import DBConnection

db = DBConnection()
conn = db.connect()
print("Connection OK")
conn.close()

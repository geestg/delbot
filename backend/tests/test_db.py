from app.database.postgres import engine

try:
    connection = engine.connect()

    print("DATABASE CONNECTED")

    connection.close()

except Exception as e:
    print("ERROR:", e)
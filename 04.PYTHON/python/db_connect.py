import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    password="Hari@2955",
    database="swiftship_logistics_db"
)

if connection.is_connected():
    print("MySQL connected successfully!")
    print("Database:", connection.database)

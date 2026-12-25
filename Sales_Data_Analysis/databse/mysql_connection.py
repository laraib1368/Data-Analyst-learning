import mysql.connector


connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Urw@1368",
    database="sales_analysis"
)

if connection.is_connected():
    print("MySQL connection successful!")

connection.close()
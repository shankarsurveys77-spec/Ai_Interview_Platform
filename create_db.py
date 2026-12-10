import pymysql

# MySQL connection details
connection = pymysql.connect(
    host="localhost",
    user="root",
    password="0719"
)

try:
    cursor = connection.cursor()

    # Create database
    cursor.execute(
        "CREATE DATABASE IF NOT EXISTS ai_interview_db"
    )

    print("Database created successfully!")

finally:
    cursor.close()
    connection.close()
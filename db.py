import mysql.connector


# ==========================
# Database Connection
# ==========================

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="actowiz",
    database="fastapi_db"
)
cursor = conn.cursor()
print("Database Connected")

# Create Table

cursor.execute(
    """
CREATE TABLE IF NOT EXISTS users(
    id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    age INT NOT NULL,
    mobile_no VARCHAR(20) NOT NULL,
    gender VARCHAR(20) NOT NULL,
    email VARCHAR(100)
)
"""
)
conn.commit()
print("Table Created")
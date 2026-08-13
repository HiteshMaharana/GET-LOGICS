# import mysql.connector as c
# con=c.connect(host="localhost",user="root",password="@Hitesh123",database="googly")
# if con.is_connected():
#     print("connected")



import sqlite3

# Step 1: Connect to database (file will be created if doesn't exist)
conn = sqlite3.connect("student")

# Step 2: Create cursor object
cursor = conn.cursor()

# Step 3: Create table
create_table_query = """
CREATE TABLE IF NOT EXISTS students (
    roll_no INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    course TEXT,
    marks REAL
)   
"""

cursor.execute(create_table_query)
print("Table 'students' created successfully!")

# Step 4: Close connection
cursor.close()
conn.close()

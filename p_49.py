import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="college"
)
cur = conn.cursor()

cur.execute("CREATE TABLE IF NOT EXISTS student (rollno INT, name VARCHAR(50))")
cur.execute("INSERT INTO student VALUES (110, 'mitesh')")
cur.execute("INSERT INTO student VALUES (108, 'sidh')")
conn.commit()

print("table created and records inserted")
conn.close()

import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="college"
)
cur = conn.cursor()

cur.execute("SELECT * FROM student")
print("fetchone:", cur.fetchone())
cur.fetchall()  # clears remaining unread rows before the next query

cur.execute("SELECT * FROM student")
print("fetchmany:", cur.fetchmany(2))
cur.fetchall()  # clears any remaining unread rows

cur.execute("SELECT * FROM student")
print("fetchall:", cur.fetchall())

conn.close()

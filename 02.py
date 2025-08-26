import mysql.connector

# Set up MySQL connection
mydb = mysql.connector.connect(
    host='localhost',
    user='root',
    password='1234',
    database='kunal'
    
)


cur = mydb.cursor()
query = "delete from student where  id=5;"

cur.execute(query)
mydb.commit()
# Create cursor object
import mysql.connector

# Set up MySQL connection
mydb = mysql.connector.connect(
    host='localhost',
    user='root',
    password='1234',
    database='kunal'
    
)

#
a=6
b="Mohit"
c=55
d="IOT"

cur = mydb.cursor()
query = "INSERT INTO student (Id, Name, Age, Course) VALUES (%s,%s,%s,%s)"
tup=(a,b,c,d)
cur.execute(query,tup)
mydb.commit()
# Create cursor object
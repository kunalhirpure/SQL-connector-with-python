import mysql.connector

# Set up MySQL connection
mydb = mysql.connector.connect(
    host='localhost',
    user='root',
    password='1234',
    database='kunal'
    
)

#
a=1
b="Mohit"
c="55"
d="IOT"

cur = mydb.cursor()

#query = "truncate table table_name;"
query = "drop table table_name;"
#tup=(a,b,c,d)
cur.execute(query)
mydb.commit()
# Create cursor object
import mysql.connector

# Set up MySQL connection
mydb = mysql.connector.connect(
    host='localhost',
    user='root',
    password='1234',
    database='kunal'
    
)


cur = mydb.cursor()
query = "create table table_name (Id int,Name varchar(50), Age int, Course varchar(50));"

cur.execute(query)
mydb.commit()
# Create cursor object
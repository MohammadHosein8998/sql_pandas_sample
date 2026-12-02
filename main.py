
import mysql.connector



# connection
connection = mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    passwd="root",
    database="mftplus"
)


# operation
cursor = connection.cursor()


name = input("Enter your name: ")
family = input("Enter your family name: ")
username = input("Enter your username: ")

cursor.execute("insert into persons (name,family,username) values (%s,%s,%s);" ,
               (name, family, username))

connection.commit()

cursor.execute("select * from persons")

print(cursor.fetchall())




# disconnect from data
cursor.close()
connection.close()



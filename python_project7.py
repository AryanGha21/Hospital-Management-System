from mysql import connector
connection=connector.connect(user="root",password="aryan",db="Project",host="localhost")
cursor=connection.cursor()
cursor.execute("select sum(Amount) from Patient_Record where outdoor='y' ")
result = cursor.fetchone()

print("Total Amount:", result[0])

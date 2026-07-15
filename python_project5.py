from mysql import connector
connection=connector.connect(user="root",password="aryan",db="Project",host="localhost")
cursor=connection.cursor()
cursor.execute("select * from Patient_Rehab_table")

table=cursor.fetchall()
for i in table:
    print(i)
from mysql import connector

def display_rehab_records():
    connection = connector.connect(
        user="root",
        password="aryan",
        db="Project",
        host="localhost"
    )

    cursor = connection.cursor()
    cursor.execute("SELECT * FROM Patient_Rehab_table")

    table = cursor.fetchall()

    for i in table:
        print(i)

    cursor.close()
    connection.close()

if __name__ == "__main__":
    display_rehab_records()
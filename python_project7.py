from mysql import connector

def calculate_outdoor_amount():

    connection = connector.connect(
        user="root",
        password="aryan",
        db="Project",
        host="localhost"
    )

    cursor = connection.cursor()

    cursor.execute(
        "SELECT SUM(Amount) FROM Patient_Record WHERE outdoor='y'"
    )

    result = cursor.fetchone()

    print("Total Amount:", result[0])

    cursor.close()
    connection.close()

if __name__ == "__main__":
    calculate_outdoor_amount()
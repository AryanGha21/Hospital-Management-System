from mysql import connector

def display_patient_records():
    connection = connector.connect(
        user="root",
        password="aryan",
        host="localhost",
        db="Project"
    )

    cursor = connection.cursor()
    cursor.execute("SELECT * FROM Patient_Record")

    records = cursor.fetchall()

    for i in records:
        print("Patient Number       :", i[0])
        print("Patient Name         :", i[1])
        print("Address              :", i[2])
        print("City                 :", i[3])
        print("Country              :", i[4])
        print("Outdoor              :", i[5])
        print("Indoor               :", i[6])
        print("Date of Consultation :", i[7])
        print("Consulting Doctor    :", i[8])
        print("Other Doctor         :", i[9])
        print("Health Problem       :", i[10])
        print("Diagnosis            :", i[11])
        print("Cell Number          :", i[12])
        print("Email                :", i[13])
        print("-" * 50)

        input("Press Enter to view next patient...")

    cursor.close()
    connection.close()

if __name__ == "__main__":
    display_patient_records()
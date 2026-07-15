import mysql.connector
def add_patient_record():

    conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="aryan",
    database="Project"
)

    cursor = conn.cursor()

    while True:
        PSrno = int(input("Enter Patient Serial No: "))
        Pname = input("Enter Patient  Name: ")
        Address = input("Enter Patient Address ")
        city = input("Enter City ")
        Country = input("Enter country ")
        outdoor = input("Enter outdoor(y/n) ")
        indoor = input("Enter indoor(y/n) ")
        Dateofconsultation = input("Enter date ")
        Consulting_drname = input("Enter Dr Name: ")

        other_drname_consult = input("enter other dr name")
        health_Prblm = input("Enter health problem:")
        diagnosis=input("enter diagnoases:")
        cellno = int(input("Enter cell Number: "))
        email=input("enter email:")
        Amount=eval(input("enter amount:"))

        query = """
        INSERT INTO Patient_Record
        VALUES
        (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s,
        %s, %s, %s, %s,%s)
        """

        values = (
            PSrno,
            Pname,
            Address,
            city,
            Country,
            outdoor,
            indoor,
            Dateofconsultation,
            Consulting_drname,
            other_drname_consult,
            health_Prblm,
            diagnosis,
            cellno,
            email,
            Amount
        )

        cursor.execute(query, values)
        conn.commit()

        print("Patient record added successfully.")

        choice = input("Do you want to add another hospitalized patient? (Y/N): ").upper()
        if choice != "Y":
            break

    cursor.close()
    conn.close()

    print("Database connection closed.")


if __name__ == "__main__":
    add_patient_record()
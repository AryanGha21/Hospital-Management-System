from mysql import connector


def add_doctor():

    connection = connector.connect(
        user="root",
        password="aryan",
        host="localhost",
        db="Project"
    )

    cursor = connection.cursor()

    while True:
        drno = int(input("Enter Doctor Number: "))
        drname = input("Enter Doctor Name: ")
        education = input("Enter Education: ")
        medical_specialization = input("Enter Medical Specialization: ")
        core_specialization = input("Enter Core Specialization: ")
        experience = int(input("Enter Experience (Years): "))
        date_of_join = input("Enter Date of Join (YYYY-MM-DD): ")
        day_available = input("Enter Day Available: ")
        address = input("Enter Address: ")
        city = input("Enter City: ")
        country = input("Enter Country: ")
        nationality = input("Enter Nationality: ")
        dr_cellno = input("Enter Cell Number: ")
        dr_home_no = input("Enter Home Number: ")
        dr_email = input("Enter Email: ")

        query = """
        INSERT INTO doctors_Main_Details
        (Drno, drName, Education, Medical_spelization,
        Core_spelization, Experience, Date_of_join,
        Day_available, Address, City, Country,
        Dr_Nationality, Dr_cellNo, dr_home_no, dr_email)
        VALUES
        (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

        values = (
            drno,
            drname,
            education,
            medical_specialization,
            core_specialization,
            experience,
            date_of_join,
            day_available,
            address,
            city,
            country,
            nationality,
            dr_cellno,
            dr_home_no,
            dr_email
        )

        cursor.execute(query, values)
        connection.commit()

        print("Doctor record inserted successfully.")

        choice = input("Do you want to add more doctor records (Y/N): ").upper()

        if choice != "Y":
            break

    cursor.close()
    connection.close()

    print("Database connection closed.")


if __name__ == "__main__":
    add_doctor()
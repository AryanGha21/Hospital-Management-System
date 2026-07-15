import mysql.connector

def add_hospitalized_patient():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="aryan",
        database="Project"
    )

    cursor = conn.cursor()

    while True:
        hsptpno = int(input("Enter Hospitalization Number: "))
        patient_fname = input("Enter Patient First Name: ")
        patient_lname = input("Enter Patient Last Name: ")
        attender_name = input("Enter Attender Name: ")
        attender_contact_no = input("Enter Attender Contact Number: ")
        alternate_contact_no = input("Enter Alternate Contact Number: ")
        adm_doctor = input("Enter Admitting Doctor: ")
        treatment = input("Enter Treatment: ")
        diagnosis = input("Enter Diagnosis: ")

        icu = input("ICU (Y/N): ").upper()
        micu = input("MICU (Y/N): ").upper()
        ccu = input("CCU (Y/N): ").upper()
        causality = input("Causality (Y/N): ").upper()

        room_no = int(input("Enter Room Number: "))
        room_floor = int(input("Enter Room Floor: "))
        room_type = input("Enter Room Type: ")

        dateof_hospitalization = input("Enter Date of Hospitalization (YYYY-MM-DD): ")
        admission_time = input("Enter Admission Time (HH:MM:SS): ")
        discharge_date = input("Enter Discharge Date (YYYY-MM-DD): ")

        room_charges_perday = float(input("Enter Room Charges Per Day: "))
        nofdays_hospitalized = int(input("Enter Number of Days Hospitalized: "))
        advance_amount = float(input("Enter Advance Amount: "))

        medical_insurance = input("Medical Insurance (Y/N): ").upper()
        insurance_name = input("Enter Insurance Name: ")
        insurance_no = input("Enter Insurance Number: ")

        query = """
        INSERT INTO Master_table
        (hsptpno, patient_fname, patient_lname, attender_name,
        attender_contact_no, alternate_contact_no, adm_doctor,
        treatment, diagnosis, icu, micu, ccu, causality,
        room_no, room_floor, room_type,
        dateof_hospitalization, admission_time, discharge_date,
        room_charges_perday, nofdays_hospitalized,
        advance_amount, medical_insurance,
        insurance_name, insurance_no)
        VALUES
        (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s,
         %s, %s, %s, %s, %s, %s, %s, %s, %s,
         %s, %s, %s, %s, %s, %s)
        """

        values = (
            hsptpno,
            patient_fname,
            patient_lname,
            attender_name,
            attender_contact_no,
            alternate_contact_no,
            adm_doctor,
            treatment,
            diagnosis,
            icu,
            micu,
            ccu,
            causality,
            room_no,
            room_floor,
            room_type,
            dateof_hospitalization,
            admission_time,
            discharge_date,
            room_charges_perday,
            nofdays_hospitalized,
            advance_amount,
            medical_insurance,
            insurance_name,
            insurance_no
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
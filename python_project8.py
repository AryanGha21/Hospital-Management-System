from python_project import add_doctor
from python_project2 import add_hospitalized_patient
from python_project3 import display_patient_records
from python_project5 import display_rehab_records
from python_project6 import add_patient_record
from python_project7 import calculate_outdoor_amount

while True:

    print("\n******** HOSPITAL MANAGEMENT SYSTEM ********")
    print("1. Add Doctor Details")
    print("2. Add Hospitalized Patient Details")
    print("3. Display Patient Records")
    print("4. Display Patient Rehab Records")
    print("5. Add Patient Record")
    print("6. Calculate Total Amount Paid by Outdoor Patients")
    print("7. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        add_doctor()

    elif choice == 2:
        add_hospitalized_patient()

    elif choice == 3:
        display_patient_records()

    elif choice == 4:
        display_rehab_records()

    elif choice == 5:
        add_patient_record()

    elif choice == 6:
        calculate_outdoor_amount()

    elif choice == 7:
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")
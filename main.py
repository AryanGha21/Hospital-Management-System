import os
password = input("Set your password: ")

attempt = 0

while attempt < 4:
    user_password = input("Enter Password: ")

    if user_password == password:
        print("Login Successful")
        # Main menu here
        break
    else:
        attempt += 1
        print("Wrong Password!")

if attempt == 4:
    print("Program Terminated.")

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
        os.system("python python_project.py")

    elif choice == 2:
        os.system("python python_project2.py")

    elif choice == 3:
        os.system("python python_project3.py")

    elif choice == 4:
        os.system("python python_project5.py")

    elif choice == 5:
        os.system("python python_project6.py")

    elif choice == 6:
        os.system("python python_project7.py")

    elif choice == 7:
        print("Thank You!")
        break

    else:
        print("Invalid Choice! Please try again.")
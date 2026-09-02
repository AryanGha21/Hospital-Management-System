A full-stack data project combining *Python, **MySQL, and **Power BI* to manage hospital patient records, doctor details, admissions, billing, and rehabilitation visits — with an executive-level analytics dashboard built on top.

---

## 📌 Overview

This project simulates a real-world hospital's data management workflow:

- A *relational MySQL database* with 5 interconnected tables
- A *Python CLI application* for adding, viewing, and managing hospital records
- A *Power BI dashboard* turning raw operational data into business-ready insights

It was built as part of my Data Analyst portfolio to demonstrate database design, backend scripting, SQL querying, and BI storytelling.

---

## 🗂️ Database Schema

| Table | Description |
|---|---|
| Patient_Record | Outdoor/indoor patient details, consultations, diagnosis, billing |
| Doctors_Main_Details | Doctor profiles — specialization, experience, availability |
| Master_table | Hospitalization records — room type, ICU/MICU/CCU, insurance, admission/discharge |
| Payment | Payment mode, total dues, insurance-linked payments |
| Patient_Rehab_table | Rehab visits — department, medicines, insurance, visit payments |

Payment and Patient_Rehab_table are linked to Master_table via foreign key hsptpno.

---

## 🐍 Python Application

Built using mysql-connector-python, the CLI app supports:

| # | Feature | Module |
|---|---|---|
| 1 | Add Doctor Details | HM_Python_project_1.py |
| 2 | Add Hospitalized Patient Details | HM_Python_project_2.py |
| 3 | Display Patient Records | HM_Python_project_3.py |
| 4 | Display Patient Rehab Records | HM_Python_project_5.py |
| 5 | Add Patient Record | HM_Python_project_6.py |
| 6 | Calculate Total Amount Paid by Outdoor Patients | HM_Python_project_7.py |

All modules are tied together through a single menu-driven entry point: main.py.

---

## 📊 Power BI Dashboard

Two dashboard views were built on top of the MySQL data:

### Executive Hospital Overview
- 💰 ₹555.10K total revenue tracked
- 🏥 10 outpatient visits, 20 in-house patients
- 🛏️ 4.4 days average length of stay
- Revenue breakdown by payment mode (Insurance, Credit, Cash, UPI, Debit)
- Insurance vs. self-pay ratio
- Occupancy by room type
- Specialization-wise demand

### Patient & Operational Analytics
- Rehab department utilization
- Top consulted doctors
- Outpatient diagnosis breakdown
- Special care unit (ICU/MICU/CCU) occupancy by doctor

---

## 🛠️ Tech Stack

- *Python* — application logic, CLI interface
- *MySQL* — relational database
- *mysql-connector-python* — Python–MySQL integration
- *Power BI* — dashboarding and visualization

---

## 🚀 Getting Started

1. Clone the repository
   bash
   git clone https://github.com/SHILPA-217/<repo-name>.git
   cd <repo-name>
   

2. Set up the database
   - Run Hospital_management_project.sql in MySQL Workbench (or CLI) to create the database, tables, and sample data.

3. Configure your MySQL credentials
   - Update the user, password, and host fields in each Python file's mysql.connector.connect() call to match your local MySQL setup.

4. Install dependencies
   bash
   pip install mysql-connector-python
   

5. Run the application
   bash
   python main.py
   

---

## 📈 Future Improvements

- Move DB credentials to environment variables instead of hardcoding
- Add input validation and error handling for all user prompts
- Build a lightweight GUI (Tkinter/Streamlit) on top of the existing logic
- Add automated tests for database operations

---

## 👩‍💻 Author

*Aryan Ghai*
Aspiring Data Analyst | Python · SQL · Power BI · Tableau
🔗 [GitHub](https://github.com/AryanGha21)

---

⭐ If you found this project useful or interesting, feel free to star the repo!

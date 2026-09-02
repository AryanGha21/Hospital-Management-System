show databases;
use project;
show tables;
select * from doctors_main_details;

INSERT INTO doctors_main_details VALUES
(7001, 'Dr. Mehta', 'MBBS, MD', 'General Medicine', 'Internal Medicine', 12, '2015-06-10', 'Mon-Sat', 'MG Road', 'Bangalore', 'India', 'Indian', 9876500001, 8022334455, 'mehta@hospital.com'),
(7002, 'Dr. Gupta', 'MBBS, DM', 'Cardiology', 'Interventional Card', 15, '2012-03-15', 'Mon-Fri', 'Indiranagar', 'Bangalore', 'India', 'Indian', 9876500002, 8022334456, 'gupta@hospital.com'),
(7003, 'Dr. Singh', 'MBBS, MS', 'Orthopedics', 'Joint Replacement', 10, '2018-01-20', 'Tue-Sun', 'Koramangala', 'Bangalore', 'India', 'Indian', 9876500003, 8022334457, 'singh@hospital.com'),
(7004, 'Dr. Nair', 'MBBS, BDS', 'Dentistry', 'Orthodontics', 8, '2019-11-05', 'Mon-Sat', 'Whitefield', 'Bangalore', 'India', 'Indian', 9876500004, 8022334458, 'nair@hospital.com'),
(7005, 'Dr. Joshi', 'MBBS, MS', 'Ophthalmology', 'Cataract Surgery', 14, '2014-08-12', 'Mon-Fri', 'HSR Layout', 'Bangalore', 'India', 'Indian', 9876500005, 8022334459, 'joshi@hospital.com'),
(7006, 'Dr. Khan', 'MBBS, MS', 'ENT', 'Rhinology', 9, '2017-04-18', 'Mon-Sat', 'Jayanagar', 'Bangalore', 'India', 'Indian', 9876500006, 8022334460, 'khan@hospital.com'),
(7007, 'Dr. Reddy', 'MBBS, MD', 'Pulmonology', 'Critical Care', 11, '2016-09-25', 'Mon-Fri', 'Electronic City', 'Bangalore', 'India', 'Indian', 9876500007, 8022334461, 'reddy@hospital.com'),
(7008, 'Dr. Sharma', 'MBBS, BPT', 'Physiotherapy', 'Sports Rehab', 7, '2020-02-14', 'Mon-Sat', 'Hebbal', 'Bangalore', 'India', 'Indian', 9876500008, 8022334462, 'sharma@hospital.com');


INSERT INTO Payment VALUES
(1, 1001, 4, 11000.00, 'Insurance', 'Y', '2026-03-05'),
(2, 1002, 8, 65000.00, 'Credit', 'Y', '2026-03-10'),
(3, 1003, 6, 30000.00, 'Cash', 'N', '2026-03-09'),
(4, 1004, 2, 5400.00, 'UPI', 'Y', '2026-03-06'),
(5, 1005, 7, 27500.00, 'Insurance', 'Y', '2026-03-12'),
(6, 1006, 2, 6300.00, 'Debit', 'N', '2026-03-08'),
(7, 1007, 8, 78000.00, 'Insurance', 'Y', '2026-03-15'),
(8, 1008, 3, 13600.00, 'Cash', 'N', '2026-03-11'),
(9, 1009, 5, 32500.00, 'Credit', 'Y', '2026-03-14'),
(10, 1010, 3, 11400.00, 'UPI', 'Y', '2026-03-13');

INSERT INTO master_table VALUES
(1011, 'Suresh', 'Raina', 'Anita Raina', 9876543220, 912345678911, 'Dr. Mehta', 'Cardiology', 'Heart Attack', 'Y', 'N', 'Y', 'N', 204, 2, 'VIP Ward', '2026-03-11', '14:00:00', '2026-03-18', 5500.00, 7, 20000.00, 'Y', 'Star Health', 'INS1011'),
(1012, 'Kavita', 'Krishnan', 'Ravi Krishnan', 9876543221, 912345678912, 'Dr. Mehta', 'Physiotherapy', 'Spine Injury', 'N', 'Y', 'N', 'N', 107, 1, 'Special Ward', '2026-03-12', '11:15:00', '2026-03-16', 3200.00, 4, 8000.00, 'Y', 'HDFC Ergo', 'INS1012'),
(1013, 'Rajesh', 'Khanna', 'Tina Khanna', 9876543222, 912345678913, 'Dr. Gupta', 'Cardiology', 'Angina', 'N', 'N', 'Y', 'N', 205, 2, 'Semispecial', '2026-03-13', '10:45:00', '2026-03-17', 2600.00, 4, 10000.00, 'N', '', ''),
(1014, 'Meena', 'Kumari', 'Sunil Dutt', 9876543223, 912345678914, 'Dr. Gupta', 'Cardiology', 'Arrhythmia', 'Y', 'N', 'N', 'N', 206, 2, 'VIP Ward', '2026-03-14', '08:30:00', '2026-03-22', 6000.00, 8, 30000.00, 'Y', 'ICICI Lombard', 'INS1014'),
(1015, 'Alok', 'Nath', 'Seema Nath', 9876543224, 912345678915, 'Dr. Singh', 'Orthopedic', 'Hip Fracture', 'N', 'N', 'N', 'Y', 108, 1, 'General', '2026-03-15', '16:20:00', '2026-03-20', 1600.00, 5, 5000.00, 'N', '', ''),
(1016, 'Sunita', 'Williams', 'Paul Williams', 9876543225, 912345678916, 'Dr. Singh', 'Orthopedic', 'Sprain', 'N', 'N', 'N', 'N', 109, 1, 'General', '2026-03-16', '09:10:00', '2026-03-18', 1500.00, 2, 3000.00, 'Y', 'Care Health', 'INS1016'),
(1017, 'Manish', 'Malhotra', 'Karan Johar', 9876543226, 912345678917, 'Dr. Nair', 'Dental', 'Root Canal', 'N', 'N', 'N', 'N', 110, 1, 'Semispecial', '2026-03-17', '13:00:00', '2026-03-19', 2100.00, 2, 4000.00, 'N', '', ''),
(1018, 'Pankaj', 'Tripathi', 'Mridula Tripathi', 9876543227, 912345678918, 'Dr. Joshi', 'Eye Surgery', 'Glaucoma', 'N', 'N', 'N', 'N', 302, 3, 'Special Ward', '2026-03-18', '10:00:00', '2026-03-21', 2800.00, 3, 7000.00, 'Y', 'Niva Bupa', 'INS1018'),
(1019, 'Divya', 'Dutta', 'Sanjay Dutta', 9876543228, 912345678919, 'Dr. Khan', 'ENT', 'Tonsillitis', 'N', 'N', 'N', 'N', 111, 1, 'General', '2026-03-19', '15:30:00', '2026-03-21', 1300.00, 2, 2500.00, 'N', '', ''),
(1020, 'Sanjay', 'Mishra', 'Ritu Mishra', 9876543229, 912345678920, 'Dr. Mehta', 'Physiotherapy', 'Neck Pain', 'N', 'N', 'N', 'N', 112, 1, 'General', '2026-03-20', '11:45:00', '2026-03-23', 1400.00, 3, 3500.00, 'Y', 'Star Health', 'INS1020');

INSERT INTO Payment VALUES
(11, 1011, 7, 58500.00, 'Insurance', 'Y', '2026-03-18'),
(12, 1012, 4, 20800.00, 'Credit', 'Y', '2026-03-16'),
(13, 1013, 4, 20400.00, 'Cash', 'N', '2026-03-17'),
(14, 1014, 8, 78000.00, 'Insurance', 'Y', '2026-03-22'),
(15, 1015, 5, 13000.00, 'UPI', 'N', '2026-03-20'),
(16, 1016, 2, 6000.00, 'Debit', 'Y', '2026-03-18'),
(17, 1017, 2, 8200.00, 'Cash', 'N', '2026-03-19'),
(18, 1018, 3, 15400.00, 'Insurance', 'Y', '2026-03-21'),
(19, 1019, 2, 5100.00, 'UPI', 'N', '2026-03-21'),
(20, 1020, 3, 7700.00, 'Credit', 'Y', '2026-03-23');

INSERT INTO Patient_Rehab_table VALUES
(11, '2026-03-19', 1011, 'Cardiology', 'Y', 'Cardiac Rehab Meds', 3500.00, 'Y', 'Star Health', 'INS1011', 'Suresh Raina', 'TPA1011', 9876543311),
(12, '2026-03-17', 1012, 'Physiotherapy', 'Y', 'Spine Support Gel', 1600.00, 'Y', 'HDFC Ergo', 'INS1012', 'Kavita Krishnan', 'TPA1012', 9876543312),
(13, '2026-03-18', 1013, 'Cardiology', 'N', 'Blood Thinners', 2200.00, 'N', '', '', '', '', 9876543313),
(14, '2026-03-21', 1015, 'Ortho', 'Y', 'Calcium & Vitamin D', 1900.00, 'N', '', '', '', '', 9876543314),
(15, '2026-03-24', 1020, 'Physiotherapy', 'Y', 'Pain Relief Spray', 1100.00, 'Y', 'Star Health', 'INS1020', 'Sanjay Mishra', 'TPA1020', 9876543315);






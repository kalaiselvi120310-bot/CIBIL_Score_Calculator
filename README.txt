==============================================
        CIBIL SCORE CALCULATOR SYSTEM
==============================================

1. PROJECT TITLE
----------------
CIBIL Score Calculator System Using Python


2. PROJECT DESCRIPTION
----------------------
This project is a Python-based mini application that simulates
a credit scoring system similar to the CIBIL score system used in India.

The program calculates a credit score between 300 and 900
based on financial factors provided by the user.

It also categorizes the score and saves the report in a CSV file.


3. OBJECTIVE
------------
To understand and implement:
- Python functions
- Conditional statements
- File handling (CSV)
- Real-world financial scoring logic


4. FEATURES
-----------
✔ Calculates credit score (300 – 900 range)
✔ Categorizes score (Excellent, Good, Fair, Poor)
✔ Stores report automatically in CSV file
✔ Saves date and time of calculation
✔ Supports multiple user records


5. FACTORS USED FOR SCORE CALCULATION
-------------------------------------
1. Payment History (35%)
2. Credit Utilization (30%)
3. Credit History Length (15%)
4. Credit Mix (10%)
5. Credit Inquiries (10%)

These weightages are used to simulate how credit scoring works.


6. TECHNOLOGIES USED
--------------------
- Python 3
- CSV Module
- OS Module
- Datetime Module


7. PROJECT FILE STRUCTURE
--------------------------
CIBIL_Project/
│
├── cibil_score.py
├── cibil_report.csv (auto-generated)
└── README.txt


8. HOW TO RUN THE PROJECT
--------------------------
Step 1: Open the project folder.
Step 2: Open terminal or command prompt.
Step 3: Run the following command:

        python cibil_score.py

Step 4: Enter the required financial details.
Step 5: View the calculated credit score.
Step 6: Check the generated file: cibil_report.csv


9. OUTPUT
---------
The program displays:
- Credit Score
- Score Category

It also creates/updates a CSV file containing:
Name | Score | Category | Date


10. SCORE CATEGORY RANGE
-------------------------
800 – 900 : Excellent
750 – 799 : Very Good
700 – 749 : Good
650 – 699 : Fair
Below 650 : Poor


11. LEARNING OUTCOMES
---------------------
- Understanding credit score logic
- Working with functions in Python
- File handling using CSV
- Real-world financial application simulation


12. AUTHOR
----------
Developed by: Kalai Selvi
Project Type: Mini Project
Language Used: Python


==============================================
END OF FILE
==============================================
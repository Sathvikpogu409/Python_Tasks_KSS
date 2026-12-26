STUDENTHUB — STUDENT MANAGEMENT SYSTEM
======================================

A redesigned, responsive student directory built with Python Flask, SQLite,
HTML, CSS and JavaScript.

FEATURES
--------
* Add student profiles with Name, Age, Department and Gender.
* Display student details in a clean, responsive directory.
* Search students by name as you type.
* Shows "Student not found" when no name matches the search.
* Edit records using the pencil icon.
* Delete records using the dustbin icon (asks for confirmation).
* Dashboard cards show total students and unique departments.
* Click the Departments card to view each department and its student count.
* View student details using the eye icon in each student row.
* Open workspace information using the top-right profile icon.
* The Directory Status card has been removed.
* Data is stored in students.db and remains available after restarting.

RUN ON WINDOWS (EASY METHOD)
----------------------------
1. Extract the ZIP file.
2. Open the extracted Student_Management_Pro folder.
3. Double-click run.bat.
4. The first run creates a virtual environment and installs Flask.
5. Your browser opens at http://127.0.0.1:5001.

Keep the black command window open while using the website.

MANUAL RUN (OPTIONAL)
---------------------
Open Command Prompt in this folder and run:

    python -m venv venv
    venv\Scripts\activate
    python -m pip install -r requirements.txt
    python app.py

Then open http://127.0.0.1:5001.

NOTES
-----
* Requires Python 3.10 or newer.
* Internet is required only for first-time package installation and for
  loading the optional Google Fonts. The application itself runs locally.
* Student data is saved in students.db in this folder.
* To reset all records, stop the app and delete students.db. It will be
  recreated automatically when the application starts.

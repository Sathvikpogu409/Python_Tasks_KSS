STUDENTHUB - MYSQL EDITION
===========================

This is a MySQL-backed version of the FIRST uploaded StudentHub project.
The original StudentHub dashboard, styling, modal forms, search, department
summary, view/edit/delete actions, and page URL are retained. SQLite storage
has been replaced with MySQL through FastAPI + SQLAlchemy + PyMySQL.

LOCAL URLS (same frontend URL as your first project)
  StudentHub website: http://127.0.0.1:5001
  API documentation:  http://127.0.0.1:8000/docs
  API endpoint:       http://127.0.0.1:8000/api/students

DATABASE FIELDS
  students: id (auto increment), name, age, department, gender
This intentionally follows the first project's student profile fields.
The second uploaded MySQL example's course/marks fields are not used because
they do not exist in the first StudentHub interface.

STEP 1 - CREATE DATABASE IN MYSQL WORKBENCH
Open MySQL Workbench and execute:
  CREATE DATABASE student_db
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

The application creates the 'students' table automatically on API startup.

STEP 2 - SET YOUR MYSQL PASSWORD
Open sms_mysql.py and find DATABASE_URL near the top:
  mysql+pymysql://root:YOUR_PASSWORD@127.0.0.1:3306/student_db
Replace YOUR_PASSWORD with your actual MySQL root password.
Do not include angle brackets. If the password contains URL-special
characters (such as @, /, #, or :), URL-encode the password portion.
Alternatively, set DATABASE_URL as an environment variable before starting
the API. Never share your database password.

STEP 3 - RUN
The run.bat file is optional; you do not need it. For manual execution,
open two PowerShell or Command Prompt windows in this folder:

Window 1:
  python -m venv venv
  venv\Scripts\activate
  python -m pip install -r requirements.txt
  python -m uvicorn sms_mysql:app --host 127.0.0.1 --port 8000

Window 2:
  venv\Scripts\activate
  python app.py

Then visit http://127.0.0.1:5001.

STEP 4 - VERIFY DATA IN WORKBENCH
  USE student_db;
  SELECT * FROM students ORDER BY id DESC;

CREATE, READ, UPDATE and DELETE from the StudentHub page are written
directly to MySQL. Records persist after the app is stopped/restarted.

TROUBLESHOOTING
- Access denied: check username/password in DATABASE_URL.
- Unknown database 'student_db': run the CREATE DATABASE command above.
- Can't connect to MySQL server: start your local MySQL server in Workbench
  / MySQL Installer / Windows Services.
- Website loads but cannot connect: ensure the FastAPI window is running
  and http://127.0.0.1:8000/docs opens.
- Port already in use: stop the older process using port 5001 or 8000.

REQUIREMENTS
Python 3.10+, MySQL Server 8.x (or compatible), MySQL Workbench optional.
Internet is needed to install Python packages and load Google Fonts.


RUN USING PYTHON IDLE (NO VS CODE, NO RUN.BAT)
----------------------------------------------
This project needs BOTH the API (port 8000) and website (port 5001) running.

1. First install the requirements once, using a Windows Command Prompt
   opened in this project folder:
       python -m venv venv
       venv\Scripts\activate
       python -m pip install -r requirements.txt

2. Start the API in IDLE:
   - Open IDLE. Use File > Open and select sms_mysql.py.
   - Press F5 (Run > Run Module). Keep this IDLE session running.
   - The API is available at http://127.0.0.1:8000/docs.

3. Start the website in a SECOND IDLE session/window:
   - Open another IDLE window/session.
   - Open app.py and press F5. Keep this session running too.
   - Open http://127.0.0.1:5001 in your browser.

To stop either server, use Ctrl+C in its IDLE Shell or close that IDLE
session. Start MySQL Server before starting the API.

POWERSHELL / COMMAND PROMPT METHOD (NO VS CODE OR RUN.BAT)
---------------------------------------------------------------
After activating the venv and installing requirements, use two terminal
windows in the project folder. In window 1 run:
    venv\Scripts\activate
    python -m uvicorn sms_mysql:app --reload

In CMD window 2 run:
    venv\Scripts\activate
    python app.py

Then visit http://127.0.0.1:5001. The run.bat file is optional and is
not required for either method.


IMPORTANT FRONTEND/API CONNECTION
---------------------------------
The dashboard sends its /api/students requests to http://127.0.0.1:8000,
where the FastAPI service runs. The website itself remains at port 5001.
Keep both server windows open while using the website.

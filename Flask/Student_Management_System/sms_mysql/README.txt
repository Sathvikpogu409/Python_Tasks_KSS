STUDENT MANAGEMENT SYSTEM - MYSQL VERSION

This project follows the structure of the supplied ToDo_MySQL reference:
- FastAPI backend on port 8000
- Flask frontend on port 5001
- MySQL database storage using SQLAlchemy and PyMySQL

PROJECT FILES
sms_mysql.py             FastAPI backend and CRUD operations
app.py                   Flask page server
requirements.txt         Required Python packages
templates/index.html     Student Management UI
static/style.css         Page styling

STEP 1 - CREATE THE DATABASE
Open MySQL Workbench and run:
    CREATE DATABASE student_db;

The students table is created automatically when sms_mysql.py connects
successfully to the database.

STEP 2 - SET YOUR MYSQL PASSWORD
Open sms_mysql.py and replace YOUR_PASSWORD in DATABASE_URL with your
own MySQL root password:
    mysql+pymysql://root:YOUR_PASSWORD@localhost:3306/student_db

Do not share your password. If it contains URL-reserved characters such
as @, URL-encode those characters.

STEP 3 - INSTALL PACKAGES
Open CMD in this project folder:
    python -m venv venv
    venv\\Scripts\\activate
    python -m pip install -r requirements.txt

STEP 4 - START FASTAPI (CMD WINDOW 1)
    python -m uvicorn sms_mysql:app --reload

Keep this CMD window open.
API docs: http://127.0.0.1:8000/docs

STEP 5 - START FLASK (CMD WINDOW 2)
Open a second CMD in the same project folder:
    venv\\Scripts\\activate
    python app.py

Keep this CMD window open.
Frontend: http://127.0.0.1:5001

STEP 6 - VERIFY MYSQL DATA
In MySQL Workbench:
    USE student_db;
    SELECT * FROM students;

Student records are stored in MySQL and remain after the backend restarts.

IMPORTANT
This project creates the students TABLE automatically, but the student_db
DATABASE must be created first. The password in sms_mysql.py must match
your local MySQL root password.

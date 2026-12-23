STUDENT MANAGEMENT SYSTEM

Project structure:
- sample.py: FastAPI backend (CRUD API)
- app.py: Flask frontend and API proxy
- templates/index.html: User interface
- static/style.css: Styling
- requirements.txt: Required packages

SETUP (Windows CMD):
1. Open CMD inside this Student_Management_System folder.
2. Create environment:
   python -m venv venv
3. Activate:
   venv\Scripts\activate
4. Install packages:
   python -m pip install -r requirements.txt

RUN BACKEND (CMD window 1):
   python -m uvicorn sample:app --reload

Keep this window open. Backend: http://127.0.0.1:8000
API docs: http://127.0.0.1:8000/docs

RUN FRONTEND (CMD window 2):
   Open another CMD in the same project folder.
   venv\Scripts\activate
   python app.py

Frontend: http://127.0.0.1:5001

IMPORTANT:
This version follows the uploaded sample.py and stores students in a Python list
(in memory). Student records will be cleared when the FastAPI backend restarts.
It does not use MySQL.

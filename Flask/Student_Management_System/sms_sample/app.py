from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)
API_URL = "http://127.0.0.1:8000"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/students", methods=["GET", "POST"])
def students_api():
    try:
        if request.method == "GET":
            response = requests.get(f"{API_URL}/students", timeout=5)
        else:
            response = requests.post(
                f"{API_URL}/students", json=request.get_json(), timeout=5
            )
        return (response.content, response.status_code, {
            "Content-Type": "application/json"
        })
    except requests.RequestException:
        return jsonify({"detail": "Backend is not running. Start sample.py with Uvicorn."}), 503

@app.route("/api/students/<int:student_id>", methods=["GET", "PUT", "DELETE"])
def student_api(student_id):
    try:
        url = f"{API_URL}/students/{student_id}"
        if request.method == "GET":
            response = requests.get(url, timeout=5)
        elif request.method == "PUT":
            response = requests.put(url, json=request.get_json(), timeout=5)
        else:
            response = requests.delete(url, timeout=5)
        if response.status_code == 204 or not response.content:
            return ("", response.status_code)
        return (response.content, response.status_code, {
            "Content-Type": "application/json"
        })
    except requests.RequestException:
        return jsonify({"detail": "Backend is not running. Start sample.py with Uvicorn."}), 503

if __name__ == "__main__":
    app.run(port=5001, debug=True)

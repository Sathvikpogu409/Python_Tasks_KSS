from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    """Render the Student Management System frontend."""
    return render_template("index.html")

if __name__ == "__main__":
    # Run the frontend on port 5001, following the ToDo_MySQL reference.
    app.run(port=5001, debug=True)

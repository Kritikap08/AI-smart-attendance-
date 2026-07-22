from flask import Flask, render_template, request
from capture_face import capture_faces
import os
import csv

app = Flask(__name__)

# Home Page
@app.route("/")
def home():
    return render_template("index.html")


# Registration Page
@app.route("/register")
def register():
    return render_template("register.html")


# Capture Face
@app.route("/capture", methods=["POST"])
def capture():

    name = request.form["name"]
    roll = request.form["roll"]
    department = request.form["department"]

    # Save Student Details
    file_exists = os.path.exists("students.csv")

    already_exists = False

    if file_exists:
        with open("students.csv", "r") as file:
            reader = csv.reader(file)
            next(reader, None)

            for row in reader:
                if len(row) > 0 and row[0] == roll:
                    already_exists = True
                    break

    with open("students.csv", "a", newline="") as file:

        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(["Roll", "Name", "Department"])

        if not already_exists:
            writer.writerow([roll, name, department])

    # Face Capture
    capture_faces(roll)

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Registration Successful</title>
    </head>
    <body>

        <h2>✅ Student Registered Successfully</h2>

        <p><b>Name:</b> {name}</p>
        <p><b>Roll Number:</b> {roll}</p>
        <p><b>Department:</b> {department}</p>

        <br>

        <a href="/">Go Back Home</a>

    </body>
    </html>
    """


# Train Model
@app.route("/train")
def train():

    os.system("python train_model.py")

    return """
    <h2>✅ Model Trained Successfully!</h2>
    <a href="/">Go Back Home</a>
    """


# Take Attendance
@app.route("/attendance")
def attendance():

    os.system("python attendance.py")

    return """
    <h2>✅ Attendance Completed!</h2>
    <a href="/">Go Back Home</a>
    """


# View Attendance
@app.route("/view")
def view():

    if not os.path.exists("attendance.csv"):
        return "<h2>No Attendance Found!</h2><a href='/'>Go Back Home</a>"

    table = """
    <h2>Attendance Record</h2>

    <table border="1" cellpadding="10">
    <tr>
        <th>Roll</th>
        <th>Name</th>
        <th>Department</th>
        <th>Date</th>
        <th>Time</th>
    </tr>
    """

    with open("attendance.csv", "r") as file:

        reader = csv.reader(file)

        for row in reader:

            table += "<tr>"

            for col in row:
                table += f"<td>{col}</td>"

            table += "</tr>"

    table += "</table><br><br><a href='/'>Go Back Home</a>"

    return table


if __name__ == "__main__":
    app.run(debug=True)
from flask import render_template
from app import app
import pandas as pd

@app.route("/dashboard")
def dashboard():

    students = pd.read_csv("data/students.csv")
    network = pd.read_csv("data/network.csv")

    avg_attendance = round(
        students["Attendance"].mean(), 2
    )

    avg_participation = round(
        students["Participation"].mean(), 2
    )

    total_bandwidth = network["Bandwidth"].sum()

    risk_students = len(
        students[students["Attendance"] < 75]
    )

    top_student = students.loc[
        students["Attendance"].idxmax()
    ]["Name"]

    return render_template(
        "dashboard.html",
        avg_attendance=avg_attendance,
        avg_participation=avg_participation,
        total_bandwidth=total_bandwidth,
        risk_students=risk_students,
        top_student=top_student
    )
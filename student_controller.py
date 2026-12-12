from flask import render_template
from app import app
import pandas as pd

@app.route("/students")
def students():

    data = pd.read_csv("data/students.csv")

    return render_template(
        "students.html",
        students=data.to_dict(orient="records")
    )
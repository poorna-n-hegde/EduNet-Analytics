from flask import render_template
from app import app

@app.route("/recommendation")
def recommendation():

    courses = [

        "Python Programming",

        "Data Analytics",

        "Machine Learning",

        "Cloud Computing",

        "UI UX Design"

    ]

    return render_template(
        "recommendation.html",
        courses=courses
    )
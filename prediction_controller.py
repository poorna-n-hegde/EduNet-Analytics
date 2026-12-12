from flask import render_template,request
from app import app

@app.route("/predict",methods=["GET","POST"])
def predict():

    result = ""

    if request.method == "POST":

        attendance = int(request.form["attendance"])
        participation = int(request.form["participation"])
        assignment = int(request.form["assignment"])

        if attendance < 75 or participation < 60 or assignment < 60:
            result = "⚠ High Risk Student"
        else:
            result = "✅ Low Risk Student"

    return render_template(
        "prediction.html",
        result=result
    )
from flask import render_template
from app import app
import pandas as pd

@app.route("/network")
def network():

    network = pd.read_csv("data/network.csv")

    bandwidth = network["Bandwidth"].sum()

    devices = len(network)

    return render_template(
        "network.html",
        bandwidth=bandwidth,
        devices=devices
    )
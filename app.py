from flask import Flask

app = Flask(__name__)

from controllers.login_controller import *
from controllers.dashboard_controller import *
from controllers.student_controller import *
from controllers.network_controller import *
from controllers.prediction_controller import *
from controllers.recommendation_controller import *

if __name__ == "__main__":
    app.run(debug=True)
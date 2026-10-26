import os

from flask import Flask, render_template, request

from infusapp.routes.auth import auth_bp
from infusapp.routes.home import home_bp
from infusapp.routes.record_history import record_history_bp
from infusapp.routes.record_patient_medi import record_patient_medi_bp
from infusapp.routes.register_nurse import register_nurse_bp

app = Flask(__name__)
app.secret_key = "jaosdjasdjoaojdajosd"

app.register_blueprint(auth_bp)
app.register_blueprint(register_nurse_bp)
app.register_blueprint(home_bp)
app.register_blueprint(record_patient_medi_bp)
app.register_blueprint(record_history_bp)

if __name__ == "__main__":
    app.run(debug=True)

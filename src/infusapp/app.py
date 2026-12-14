import os

from flask import Flask, jsonify, render_template, request, session

from infusapp.routes.auth import auth_bp
from infusapp.routes.home import home_bp
from infusapp.routes.record_add_to_database import record_add_to_database_bp
from infusapp.routes.record_history import record_history_bp
from infusapp.routes.record_medi import record_medi_bp
from infusapp.routes.record_patient import record_patient_bp
from infusapp.routes.register_nurse import register_nurse_bp

app = Flask(__name__)
app.secret_key = "jaosdjasdjoaojdajosd"


@app.route("/debug/session")
def debug_session():
    return jsonify(dict(session))


app.register_blueprint(auth_bp)
app.register_blueprint(register_nurse_bp)
app.register_blueprint(home_bp)
app.register_blueprint(record_medi_bp)
app.register_blueprint(record_history_bp)
app.register_blueprint(record_patient_bp)
app.register_blueprint(record_add_to_database_bp)

if __name__ == "__main__":
    app.run(debug=True)

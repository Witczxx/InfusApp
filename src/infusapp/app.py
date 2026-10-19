import os

from flask import Flask, render_template, request

from infusapp.routes.auth import auth_bp
from infusapp.routes.home import home_bp

app = Flask(__name__)
app.secret_key = "jaosdjasdjoaojdajosd"

app.register_blueprint(auth_bp)
app.register_blueprint(home_bp)

if __name__ == "__main__":
    app.run(debug=True)

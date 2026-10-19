import sys

from flask import Blueprint, redirect, render_template, request, session, url_for

home_bp = Blueprint("home", __name__)


@home_bp.route("/home", methods=["GET"])
def home():
    if "nurse_name" not in session:
        return redirect(url_for("auth.login"))
    return render_template("home.html")


@home_bp.route("/record_infusion", methods=["GET"])
def record_infusion():
    return redirect(url_for("auth.login"))


"""
@home_bp.route("/check_records", methods=["GET"])
def check_records():
    session.clear()
    return redirect(url_for("auth.login"))
"""


@home_bp.route("/app_explanation", methods=["GET"])
def app_explanation():
    return render_template("app_explanation.html")


@home_bp.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return redirect(url_for("auth.login"))

from pathlib import Path

from flask import Blueprint, redirect, render_template, request, session, url_for

from infusapp.db.connection import Database
from infusapp.db.nurse_repository import NurseRepository
from infusapp.models.models import Nurse
from infusapp.services.nurse_service import NurseService

db_path = Path(__file__).parent.parent.parent.parent / "data" / "infusapp.db"
auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template("index.html")
    else:
        nurse_name = request.form.get("nurse_name")
        password = request.form.get("password")
        nurse_val: Nurse | None = check_input(nurse_name=nurse_name, password=password)
        if nurse_val:
            session["nurse_name"] = nurse_val.nurse_name
            session["nurse_id"] = nurse_val.nurse_id
            return redirect(url_for("home.home"))
        else:
            return render_template("index.html", error="Wrong Name or Password.")


def check_input(nurse_name, password) -> Nurse | None:
    db = Database(db_path=db_path)
    nurse_rep = NurseRepository(db=db)
    nurse_service = NurseService(nurse_rep=nurse_rep)
    if isinstance(nurse_name, str) and isinstance(password, str):
        nurse: Nurse | None = nurse_service.login(user_input=nurse_name, pw=password)
        if nurse is not None:
            return nurse
        else:
            return None
    else:
        return None

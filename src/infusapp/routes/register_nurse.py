from pathlib import Path

from flask import Blueprint, render_template, request

from infusapp.db.connection import Database
from infusapp.db.nurse_repository import NurseRepository
from infusapp.models.models import Nurse
from infusapp.services.nurse_service import NurseService

db_path = Path(__file__).parent.parent.parent.parent / "data" / "infusapp.db"
register_nurse_bp = Blueprint("register_nurse", __name__)


@register_nurse_bp.route("/register_nurse", methods=["GET", "POST"])
def register_nurse():
    if request.method == "GET":
        return render_template("register_nurse.html")
    else:
        nurse_name = request.form.get("nurse_name")
        password = request.form.get("password")
        password_repeat = request.form.get("password_repeat")
        if (
            isinstance(nurse_name, str)
            and isinstance(password, str)
            and isinstance(password_repeat, str)
        ):
            nurse: Nurse | None = val_reg_nurse(
                nurse_name=nurse_name,
                password=password,
                password_repeat=password_repeat,
            )
            return render_template("register_nurse.html", reg_nurse=nurse)
        else:
            return render_template(
                "register_nurse.html", error="Wrong Syntax or Password Repitition Error"
            )


def val_reg_nurse(nurse_name: str, password: str, password_repeat: str) -> Nurse | None:
    db = Database(db_path=db_path)
    nurse_rep = NurseRepository(db=db)
    nurse_service = NurseService(nurse_rep=nurse_rep)
    if password == password_repeat:
        nurse: Nurse | None = nurse_service.registration(
            nurse_name=nurse_name, pw=password
        )
        return nurse
    else:
        return None

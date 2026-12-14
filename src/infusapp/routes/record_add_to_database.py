from datetime import datetime
from pathlib import Path

from flask import (
    Blueprint,
    render_template,
    request,
    session,
)

from infusapp.db.connection import Database
from infusapp.db.infusion_repository import InfusionRepository
from infusapp.models.models import Medi, Nurse, Patient
from infusapp.services.infusion_service import InfusionService

db_path = Path(__file__).parent.parent.parent.parent / "data" / "infusapp.db"

record_add_to_database_bp = Blueprint("record_add_to_database", __name__)


@record_add_to_database_bp.route("/record_data", methods=["POST"])
def confirm_medi_name():
    medi_name = request.form.get("medi_name")
    session["medi_name"] = medi_name
    add_to_database()
    return render_template(
        "record_infusion.html",
        patient_name=session["patient_name"],
        patient_id=session["patient_id"],
        medi_name=medi_name,
    )


def add_to_database():
    db = Database(db_path=db_path)
    infusion_rep = InfusionRepository(db=db)
    infusion_service = InfusionService(infusion_rep=infusion_rep)

    autofilled_medi = infusion_service.add_to_db(
        nurse=Nurse(nurse_id=session["nurse_id"], nurse_name=session["nurse_name"]),
        patient=Patient(
            patient_id=session["patient_id"],
            patient_name=session["patient_name"],
        ),
        medi=Medi(
            ingredient=session["medi_name"],
            strength="MVP",
            unit=0,
            dosage_form="MVP",
            carrier_fluid="MVP",
            total_volume=0,
            drops_per_min=0,
            ml_per_hour=0,
            start_time=datetime(2020, 1, 1, 0, 0, 0),
            stop_time=datetime(2020, 1, 1, 12, 0, 0),
        ),
    )

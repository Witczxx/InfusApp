from pathlib import Path

from flask import (
    Blueprint,
    jsonify,
    request,
    session,
)

from infusapp.db import patient_repository
from infusapp.db.connection import Database
from infusapp.db.patient_repository import PatientRepository
from infusapp.models.models import Patient
from infusapp.services.patient_service import PatientService

db_path = Path(__file__).parent.parent.parent.parent / "data" / "infusapp.db"

record_patient_bp = Blueprint("record_patient", __name__)


@record_patient_bp.route("/patient_input", methods=["POST"])
def patient_input():
    patient_name = request.form.get("patient_input")
    if patient_name:
        patient_name_val = check_patient_name(patient_name=patient_name)
        if isinstance(patient_name_val, Patient):
            session["patient_name"] = patient_name_val.patient_name
            session["patient_id"] = patient_name_val.patient_id
            return jsonify(
                patient_id=session["patient_id"], patient_name=session["patient_name"]
            )
        elif patient_name_val is True:
            return jsonify(error="Patient is not registered"), 400
        else:
            return jsonify(error="Patient Name Invalid"), 400
    else:
        return jsonify(error="Please enter Patient Name."), 400


@record_patient_bp.route("/register_patient", methods=["POST"])
def register_patient():
    patient_name = request.form.get("patient_name")
    registered_patient = patient_register_process(patient_name=patient_name)
    if registered_patient:
        session["patient_name"] = registered_patient.patient_name
        session["patient_id"] = registered_patient.patient_id
        return jsonify(
            patient_id=session["patient_id"], patient_name=session["patient_name"]
        )
    else:
        return jsonify(error="Registration failed"), 400


@record_patient_bp.route("/clear_patient", methods=["POST"])
def clear_patient_name():
    session.pop("patient_name", None)
    session.pop("patient_id", None)
    return jsonify(success=True)


def check_patient_name(patient_name: str) -> Patient | bool:
    db = Database(db_path=db_path)
    patient_rep = PatientRepository(db=db)
    patient_service = PatientService(patient_rep=patient_rep)
    patient: Patient | None = patient_service.search_for_patient(
        user_input=patient_name
    )
    if patient:
        return patient
    else:
        patient_val = patient_service.val_patient_name(user_input=patient_name)
        if patient_val:
            return True
        else:
            return False


def patient_register_process(patient_name) -> Patient | None:
    db = Database(db_path=db_path)
    patient_rep = PatientRepository(db=db)
    patient_service = PatientService(patient_rep=patient_rep)
    registered_patient = patient_service.register_patient(user_input=patient_name)
    return registered_patient

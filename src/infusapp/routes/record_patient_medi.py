from datetime import datetime
from pathlib import Path
from sqlite3 import Row

from flask import Blueprint, redirect, render_template, request, session, url_for

from infusapp.db import patient_repository
from infusapp.db.connection import Database
from infusapp.db.infusion_repository import InfusionRepository
from infusapp.db.medi_repository import MediRepository
from infusapp.db.patient_repository import PatientRepository
from infusapp.models.models import Medi, Nurse, Patient
from infusapp.services.infusion_service import InfusionService
from infusapp.services.medi_service import MediService
from infusapp.services.patient_service import PatientService

db_path = Path(__file__).parent.parent.parent.parent / "data" / "infusapp.db"

record_patient_medi_bp = Blueprint("record_patient_medi", __name__)


@record_patient_medi_bp.route("/patient_medi_input", methods=["POST"])
def patient_medi_input():
    patient_name = request.form.get("patient_input")
    medi_name = request.form.get("medi_input")
    if patient_name and medi_name:
        patient_name_val = check_patient_name(patient_name=patient_name)
        medi_name_list = search_medi_name(medi_name=medi_name.upper())
        if patient_name_val and medi_name_list:
            session["patient_name"] = patient_name_val.patient_name
            session["patient_id"] = patient_name_val.patient_id
            return render_template(
                "record_infusion.html",
                patient_name=session["patient_name"],
                patient_id=session["patient_id"],
                medi_list=medi_name_list,
            )
        else:
            return render_template(
                "record_infusion.html",
                error="Unusual Patient Name or Medication not in Database.",
            )
    else:
        return render_template(
            "record_infusion.html",
            error="Please fill out both the Patient and Medication fields.",
        )


@record_patient_medi_bp.route("/record_data", methods=["POST"])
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


def check_patient_name(patient_name: str) -> Patient | None:
    db = Database(db_path=db_path)
    patient_rep = PatientRepository(db=db)
    patient_service = PatientService(patient_rep=patient_rep)
    patient: Patient | None = patient_service.search_for_patient(
        user_input=patient_name
    )
    if patient:
        return patient
    else:
        registered_patient: Patient | None = patient_service.register_patient(
            user_input=patient_name
        )
        return registered_patient


def search_medi_name(medi_name: str) -> list | None:
    db = Database(db_path=db_path)
    medi_rep = MediRepository(db=db)
    medi_service = MediService(medi_rep=medi_rep)
    fetched_data: list[Row] = medi_service.fetch_data(user_input=medi_name)
    ingredient_list: list | None = medi_service.filter_ingredients_by_route(
        user_input=medi_name, fetched_data=fetched_data
    )
    return ingredient_list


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

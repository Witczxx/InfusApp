from pathlib import Path

from flask import Blueprint, request

from infusapp.db.connection import Database
from infusapp.db.record_repository import RecordRepository

db_path = Path(__file__).parent.parent.parent.parent / "data" / "infusapp.db"

record_history_bp = Blueprint("record_history", __name__)


@record_history_bp.route("/filtered_history", methods=["POST"])
def filtered_history():
    db = Database(db_path=db_path)
    record_rep = RecordRepository(db=db)
    nurse_name = request.form.get("nurse_name")
    patient_name = request.form.get("patient_name")
    start_time = request.form.get("start_time")
    stop_time = request.form.get("stop_time")
    filtered_data = record_rep.get_records(
        nurse_name=nurse_name,
        patient_name=patient_name,
        start_time=start_time,
        stop_time=stop_time,
    )
    return filtered_data

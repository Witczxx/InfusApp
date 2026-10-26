from datetime import datetime
from pathlib import Path
from sqlite3 import Row

from flask import Blueprint, render_template, request

from infusapp.db.connection import Database
from infusapp.db.record_repository import RecordRepository

db_path = Path(__file__).parent.parent.parent.parent / "data" / "infusapp.db"

record_history_bp = Blueprint("record_history", __name__)


@record_history_bp.route("/history", methods=["GET"])
def filtered_history():
    db = Database(db_path=db_path)
    record_rep = RecordRepository(db=db)

    nurse_name = request.args.get("nurse_name")
    nurse_name = None if nurse_name == "" else nurse_name

    patient_name = request.args.get("patient_name")
    patient_name = None if patient_name == "" else patient_name

    start_time = request.args.get("start_time")
    if start_time is not None and start_time != "":
        start_time = datetime.strptime(start_time, "%Y-%m-%dT%H:%M")
        start_time = start_time.strftime("%Y-%m-%d %H:%M")
    elif start_time == "":
        start_time = None

    stop_time = request.args.get("stop_time")
    if stop_time is not None and stop_time != "":
        stop_time = datetime.strptime(stop_time, "%Y-%m-%dT%H:%M")
        stop_time = stop_time.strftime("%Y-%m-%d %H:%M")
    elif stop_time == "":
        stop_time = None

    history_data: list[Row] = record_rep.get_records(
        nurse_name=nurse_name,
        patient_name=patient_name,
        start_time=start_time,
        stop_time=stop_time,
    )

    all_data: list[Row] = record_rep.get_records()

    nurse_name_list = []
    patient_name_list = []

    for row in all_data:
        nurse_name_list.append(row["nurse_name"])
        patient_name_list.append(row["patient_name"])

    nurse_name_set = set(nurse_name_list)
    patient_name_set = set(patient_name_list)

    return render_template(
        "record_history.html",
        history_data=history_data,
        nurse_name_set=nurse_name_set,
        patient_name_set=patient_name_set,
    )

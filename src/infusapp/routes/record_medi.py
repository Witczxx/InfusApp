from pathlib import Path
from sqlite3 import Row

from flask import (
    Blueprint,
    jsonify,
    request,
)

from infusapp.db.connection import Database
from infusapp.db.medi_repository import MediRepository
from infusapp.services.medi_service import MediService

db_path = Path(__file__).parent.parent.parent.parent / "data" / "infusapp.db"

record_medi_bp = Blueprint("record_medi", __name__)


@record_medi_bp.route("/medi_input", methods=["POST"])
def medi_input():
    medi_name = request.form.get("medi_input")
    if medi_name:
        medi_name_list = search_medi_name(medi_name=medi_name.upper().strip())
        if medi_name_list:
            return jsonify(result=medi_name_list)
        else:
            return jsonify(error="No Medication with this Name found")
    else:
        return jsonify(error="No Medication Name Input recognized")


def search_medi_name(medi_name: str) -> list | None:
    db = Database(db_path=db_path)
    medi_rep = MediRepository(db=db)
    medi_service = MediService(medi_rep=medi_rep)
    fetched_data: list[Row] = medi_service.fetch_data(user_input=medi_name)
    ingredient_list: list | None = medi_service.filter_ingredients_by_route(
        user_input=medi_name, fetched_data=fetched_data
    )
    return ingredient_list

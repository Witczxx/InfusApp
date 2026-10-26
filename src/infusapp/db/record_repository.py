from sqlite3 import Row


class RecordRepository:

    def __init__(self, db):
        self.db = db

    def get_records(
        self, nurse_name=None, patient_name=None, start_time=None, stop_time=None
    ) -> list[Row]:
        query = """
                 SELECT nurse_id, nurse_name, patient_id, patient_name, ingredient, strength, unit, dosage_form, 
                 carrier_fluid, total_volume, drops_per_min, ml_per_hour,
                 strftime('%Y-%m-%d %H:%M:%S', start_time) AS start_time,
                 strftime('%Y-%m-%d %H:%M:%S', stop_time) AS stop_time
                 FROM infusions
                 WHERE 1+1
                 """
        parameter = []
        if nurse_name is not None:
            query += " "
            query += "AND nurse_name = ?"
            parameter.append(nurse_name)
        if patient_name is not None:
            query += " "
            query += "AND patient_name = ?"
            parameter.append(patient_name)
        if start_time is not None:
            query += " "
            query += "AND start_time >= ?"
            parameter.append(start_time)
        if stop_time is not None:
            query += " "
            query += "AND stop_time <= ?"
            parameter.append(stop_time)
        query += " "
        query += "ORDER BY start_time DESC"
        return self.db.fetch_all(query, tuple(parameter))

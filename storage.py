import json
from pathlib import Path


def load_data(filename):
    path = Path(filename)
    path.parent.mkdir(parents=True, exist_ok=True)

    if not path.exists():
        path.write_text("[]", encoding="utf-8")
        return []

    try:
        data = json.loads(path.read_text(encoding="utf-8"))

        if not isinstance(data, list):
            raise ValueError("Appointment data must be a list")

        return data

    except json.JSONDecodeError as error:
        raise ValueError("Appointment database is corrupted") from error


def save_data(filename, data):
    path = Path(filename)
    path.parent.mkdir(parents=True, exist_ok=True)

    temporary_path = path.with_suffix(path.suffix + ".tmp")

    temporary_path.write_text(
        json.dumps(data, indent=4),
        encoding="utf-8"
    )

    temporary_path.replace(path)
"""Validaciones ligeras para los CSV del proyecto.

No requiere pandas ni dependencias externas: está pensada para ejecutarse
también en entornos mínimos y en CI.
"""
from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

SCHEMAS = {
    "data/parking_locations.csv": {
        "parking_id", "name", "latitude", "longitude", "capacity", "status",
        "parking_type", "source_id", "source_url", "observed_at", "notes",
    },
    "data/transit_stops.csv": {
        "stop_id", "name", "latitude", "longitude", "lines", "accessible",
        "source_id", "source_url", "observed_at", "notes",
    },
    "data/transit_observations.csv": {
        "observation_id", "stop_id", "line", "direction", "observed_at",
        "scheduled_wait_min", "actual_wait_min", "frequency_min", "fare_eur",
        "boarding_count", "alighting_count", "source_id", "source_url", "notes",
    },
}


def read_rows(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        return reader.fieldnames or [], list(reader)


def validate() -> list[str]:
    errors: list[str] = []

    for relative_path, expected in SCHEMAS.items():
        path = ROOT / relative_path
        if not path.exists():
            errors.append(f"Falta el archivo: {relative_path}")
            continue

        headers, rows = read_rows(path)
        missing = expected - set(headers)
        if missing:
            errors.append(f"{relative_path}: faltan columnas {sorted(missing)}")

        for index, row in enumerate(rows, start=2):
            for field in ("latitude", "longitude"):
                value = row.get(field, "").strip()
                if not value:
                    continue
                try:
                    number = float(value)
                except ValueError:
                    errors.append(f"{relative_path}:{index}: {field} no es numérico")
                    continue
                if field == "latitude" and not -90 <= number <= 90:
                    errors.append(f"{relative_path}:{index}: latitud fuera de rango")
                if field == "longitude" and not -180 <= number <= 180:
                    errors.append(f"{relative_path}:{index}: longitud fuera de rango")

            for field in ("capacity", "scheduled_wait_min", "actual_wait_min",
                          "frequency_min", "fare_eur", "boarding_count",
                          "alighting_count"):
                value = row.get(field, "").strip()
                if not value:
                    continue
                try:
                    if float(value) < 0:
                        errors.append(f"{relative_path}:{index}: {field} negativo")
                except ValueError:
                    errors.append(f"{relative_path}:{index}: {field} no es numérico")

    return errors


if __name__ == "__main__":
    problems = validate()
    if problems:
        raise SystemExit("\n".join(problems))
    print("Validación correcta: esquemas y valores presentes son válidos.")

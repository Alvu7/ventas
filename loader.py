"""Carga el CSV de vuelos y construye el grafo de aeropuertos."""

from __future__ import annotations

import csv
from pathlib import Path
from typing import Dict, Iterable, Optional

from airport import Airport
from graph import Graph
from utils import haversine


HEADER_ALIASES = {
    "source_airport": ["source_airport", "source", "from", "origin", "origin_airport", "src"],
    "destination_airport": [
        "destination_airport",
        "destination",
        "to",
        "dest",
        "target",
        "dst",
    ],
    "source_airport_name": ["source_airport_name", "source_name", "origin_name"],
    "destination_airport_name": ["destination_airport_name", "destination_name", "dest_name"],
    "source_city": ["source_city", "origin_city", "city_source"],
    "destination_city": ["destination_city", "dest_city", "city_destination"],
    "source_country": ["source_country", "origin_country", "country_source"],
    "destination_country": ["destination_country", "dest_country", "country_destination"],
    "source_latitude": ["source_latitude", "source_lat", "origin_latitude", "origin_lat", "src_lat"],
    "source_longitude": [
        "source_longitude",
        "source_lon",
        "source_lng",
        "origin_longitude",
        "origin_lon",
        "src_lon",
    ],
    "destination_latitude": [
        "destination_latitude",
        "destination_lat",
        "dest_latitude",
        "dest_lat",
        "dst_lat",
    ],
    "destination_longitude": [
        "destination_longitude",
        "destination_lon",
        "destination_lng",
        "dest_longitude",
        "dest_lon",
        "dst_lon",
    ],
}


class CSVLoaderError(Exception):
    """Error de validación para el archivo CSV."""


def _normalize_headers(fieldnames: Iterable[str]) -> Dict[str, str]:
    normalized = {name.strip().lower(): name for name in fieldnames if name}
    resolved: Dict[str, str] = {}

    for canonical, aliases in HEADER_ALIASES.items():
        for alias in aliases:
            if alias in normalized:
                resolved[canonical] = normalized[alias]
                break

    required = [
        "source_airport",
        "destination_airport",
        "source_latitude",
        "source_longitude",
        "destination_latitude",
        "destination_longitude",
    ]
    missing = [key for key in required if key not in resolved]
    if missing:
        raise CSVLoaderError(
            "No se encontraron columnas mínimas requeridas en el CSV: " + ", ".join(missing)
        )
    return resolved


def _get(row: Dict[str, str], colmap: Dict[str, str], key: str, default: str = "") -> str:
    original = colmap.get(key)
    if not original:
        return default
    return (row.get(original) or default).strip()


def load_graph_from_csv(csv_path: str | Path) -> Graph:
    path = Path(csv_path)
    if not path.exists():
        raise FileNotFoundError(f"No se encontró el archivo: {path}")

    graph = Graph()

    with path.open("r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        if not reader.fieldnames:
            raise CSVLoaderError("El CSV no tiene encabezados.")

        colmap = _normalize_headers(reader.fieldnames)

        for row in reader:
            source_code = _get(row, colmap, "source_airport").upper()
            dest_code = _get(row, colmap, "destination_airport").upper()
            if not source_code or not dest_code:
                continue

            try:
                src_lat = float(_get(row, colmap, "source_latitude"))
                src_lon = float(_get(row, colmap, "source_longitude"))
                dst_lat = float(_get(row, colmap, "destination_latitude"))
                dst_lon = float(_get(row, colmap, "destination_longitude"))
            except ValueError:
                continue

            source_airport = Airport(
                code=source_code,
                name=_get(row, colmap, "source_airport_name", source_code),
                city=_get(row, colmap, "source_city", "N/A"),
                country=_get(row, colmap, "source_country", "N/A"),
                latitude=src_lat,
                longitude=src_lon,
            )
            dest_airport = Airport(
                code=dest_code,
                name=_get(row, colmap, "destination_airport_name", dest_code),
                city=_get(row, colmap, "destination_city", "N/A"),
                country=_get(row, colmap, "destination_country", "N/A"),
                latitude=dst_lat,
                longitude=dst_lon,
            )

            graph.add_airport(source_airport)
            graph.add_airport(dest_airport)

            distance = haversine(src_lat, src_lon, dst_lat, dst_lon)
            graph.add_edge(source_code, dest_code, distance)

    return graph

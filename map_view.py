"""Visualización de aeropuertos y rutas sobre mapa HTML usando folium."""

from __future__ import annotations

from pathlib import Path
from typing import Iterable, List

import folium

from graph import Graph


def _map_center(graph: Graph) -> tuple[float, float]:
    if not graph.airports:
        return 0.0, 0.0
    lat_sum = sum(airport.latitude for airport in graph.airports.values())
    lon_sum = sum(airport.longitude for airport in graph.airports.values())
    count = len(graph.airports)
    return lat_sum / count, lon_sum / count


def generate_airports_map(graph: Graph, output_path: str = "mapa_aeropuertos.html") -> str:
    center = _map_center(graph)
    fmap = folium.Map(location=center, zoom_start=2, tiles="CartoDB positron")

    for airport in graph.airports.values():
        popup = (
            f"<b>{airport.code}</b><br>{airport.name}<br>{airport.city}, {airport.country}<br>"
            f"Lat: {airport.latitude:.4f}, Lon: {airport.longitude:.4f}"
        )
        folium.CircleMarker(
            location=(airport.latitude, airport.longitude),
            radius=3,
            popup=popup,
            color="#1976D2",
            fill=True,
            fill_opacity=0.8,
        ).add_to(fmap)

    output = Path(output_path)
    fmap.save(str(output))
    return str(output.resolve())


def generate_shortest_path_map(
    graph: Graph,
    path_codes: List[str],
    output_path: str = "mapa_camino_minimo.html",
) -> str:
    if not path_codes:
        raise ValueError("No hay camino para dibujar en el mapa.")

    coords = [(graph.airports[code].latitude, graph.airports[code].longitude) for code in path_codes]
    start = graph.airports[path_codes[0]]
    end = graph.airports[path_codes[-1]]

    fmap = folium.Map(location=coords[0], zoom_start=4, tiles="CartoDB positron")

    folium.PolyLine(coords, color="#D32F2F", weight=4, opacity=0.9).add_to(fmap)

    for idx, code in enumerate(path_codes):
        airport = graph.airports[code]
        color = "green" if idx == 0 else ("red" if idx == len(path_codes) - 1 else "blue")
        label = "Inicio" if idx == 0 else ("Destino" if idx == len(path_codes) - 1 else "Intermedio")
        popup = (
            f"<b>{label}</b><br><b>{airport.code}</b><br>{airport.name}<br>{airport.city}, {airport.country}"
        )
        folium.Marker(
            location=(airport.latitude, airport.longitude),
            popup=popup,
            icon=folium.Icon(color=color),
        ).add_to(fmap)

    folium.LayerControl().add_to(fmap)
    output = Path(output_path)
    fmap.save(str(output))
    return str(output.resolve())

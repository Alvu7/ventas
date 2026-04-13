"""Modelo de aeropuerto para el laboratorio de rutas aéreas."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Airport:
    """Representa un aeropuerto del grafo."""

    code: str
    name: str
    city: str
    country: str
    latitude: float
    longitude: float

    def to_display_dict(self) -> dict:
        """Retorna un diccionario simple para impresión ordenada."""
        return {
            "code": self.code,
            "name": self.name,
            "city": self.city,
            "country": self.country,
            "latitude": self.latitude,
            "longitude": self.longitude,
        }

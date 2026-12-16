"""Pakiet geometria – Lab 10, Zadanie 1 (★).

Plik __init__.py zamienia folder w PAKIET i wykonuje się przy  import geometria.
"""
__version__ = "1.0.0"

from .plaskie import circle_area, rectangle_area, triangle_area
from .bryly import sphere_volume, cuboid_volume, cylinder_volume

__all__ = [
    "circle_area", "rectangle_area", "triangle_area",
    "sphere_volume", "cuboid_volume", "cylinder_volume",
]

from dataclasses import dataclass

"""Product: an item that can go into a basket (e.g. rice, beans, coffee)."""
@dataclass(frozen=True)
class Product:
    name: str
    type: str
    description: str
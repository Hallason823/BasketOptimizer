from dataclasses import dataclass

"""BasketTemplate: a predefined basket - product name -> how many units go in each basket."""
@dataclass(frozen=True)
class BasketTemplate:
    name: str
    items: dict[str, int]
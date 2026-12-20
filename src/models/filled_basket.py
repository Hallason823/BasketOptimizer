from dataclasses import dataclass, field

"""FilledBasket: one assembled basket - its total value and the surplus units it received on top of the template."""
@dataclass
class FilledBasket:
    number: int
    value: float
    extras: dict[str, int] = field(default_factory=dict)

    def add_extra(self, product: str, unit_value: float) -> None:
        self.extras[product] = self.extras.get(product, 0) + 1
        self.value += unit_value
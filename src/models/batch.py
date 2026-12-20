from dataclasses import dataclass

"""Batch: a purchasable bundle (fardo) - a fixed quantity of one product for a fixed price."""
@dataclass(frozen=True)
class Batch:
    product: str
    quantity: int
    price: float

    @property
    def unit_price(self) -> float:
        return self.price/self.quantity
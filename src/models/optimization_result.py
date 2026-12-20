from dataclasses import dataclass, field
from models.basket_template import BasketTemplate
from models.batch import Batch
from models.filled_basket import FilledBasket

"""OptimizationResult: batches to buy, the filled baskets and the money left (or the cost of one basket when none fits)."""
@dataclass
class OptimizationResult:
    budget: float
    template: BasketTemplate
    purchases: dict[Batch, int] = field(default_factory=dict)
    baskets: list[FilledBasket] = field(default_factory=list)
    one_basket_cost: float = 0.0

    @property
    def spent(self) -> float:
        return round(sum(batch.price*count for batch, count in self.purchases.items()), 2)

    @property
    def money_left(self) -> float:
        return round(self.budget-self.spent, 2)
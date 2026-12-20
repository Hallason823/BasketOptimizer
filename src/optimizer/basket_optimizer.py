from models.basket_template import BasketTemplate
from models.batch import Batch
from models.optimization_result import OptimizationResult
from optimizer.basket_maximizer import solve
from optimizer.surplus_distributor import fill

"""Basket optimizer: maximizes the number of baskets, buys the cheapest batches for it and distributes the surplus."""
def optimize(template: BasketTemplate, batches: list[Batch], budget: float) -> OptimizationResult:
    batches = [b for b in batches if b.product in template.items]
    count, _ = solve(template, batches, budget=budget)
    if count == 0:
        _, cheapest = solve(template, batches, baskets=1)
        one_basket_cost = round(sum(b.price * n for b, n in cheapest.items()), 2)
        return OptimizationResult(budget, template, one_basket_cost=one_basket_cost)
    _, purchases = solve(template, batches, baskets=count)
    unit_value = {p: min(b.unit_price for b in batches if b.product == p) for p in template.items}
    return OptimizationResult(budget, template, purchases, fill(template, count, purchases, unit_value))
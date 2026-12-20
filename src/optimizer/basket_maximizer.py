import pulp
from models.basket_template import BasketTemplate
from models.batch import Batch

"""Basket maximizer: integer program (PuLP + HiGHS) that picks how many whole batches to buy.
With a budget it maximizes the number of baskets; with a number of baskets it finds the cheapest purchase."""
def solve(template: BasketTemplate, batches: list[Batch], budget: float = None, baskets: int = None) -> tuple[int, dict[Batch, int]]:
    problem = pulp.LpProblem("baskets", pulp.LpMaximize if baskets is None else pulp.LpMinimize)
    bought = {b: problem.add_variable(f"batch_{i}", lowBound=0, cat="Integer") for i, b in enumerate(batches)}
    cost = pulp.lpSum(round(b.price * 100) * var for b, var in bought.items())
    count = problem.add_variable("baskets", lowBound=0, cat="Integer") if baskets is None else baskets
    problem += count if baskets is None else cost
    if budget is not None:
        problem += cost <= round(budget * 100)
    for product, required in template.items.items():
        problem += pulp.lpSum(b.quantity * var for b, var in bought.items() if b.product == product) >= required * count
    if problem.solve(pulp.HiGHS(msg=False)).status != pulp.LpSolveStatus.Optimal:
        raise RuntimeError("The solver could not find an optimal solution")
    purchases = {b: round(var.value()) for b, var in bought.items() if round(var.value()) > 0}
    return (baskets if baskets is not None else round(count.value())), purchases
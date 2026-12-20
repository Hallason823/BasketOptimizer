import heapq
from models.basket_template import BasketTemplate
from models.batch import Batch
from models.filled_basket import FilledBasket

"""Surplus distributor: builds the baskets and hands each surplus unit to the basket with the lowest value so far."""
def fill(template: BasketTemplate, count: int, purchases: dict[Batch, int], unit_value: dict[str, float]) -> list[FilledBasket]:
    base_value = sum(quantity * unit_value[p] for p, quantity in template.items.items())
    baskets = [FilledBasket(i + 1, base_value) for i in range(count)]
    surplus = {p: -quantity * count for p, quantity in template.items.items()}
    for batch, bought in purchases.items():
        surplus[batch.product] += batch.quantity * bought
    units = sorted((p for p, left in surplus.items() for _ in range(left)), key=lambda p: -unit_value[p])
    queue = [(base_value, i) for i in range(count)]
    for product in units:
        _, i = heapq.heappop(queue)
        baskets[i].add_extra(product, unit_value[product])
        heapq.heappush(queue, (baskets[i].value, i))
    return baskets
from itertools import groupby
from models.optimization_result import OptimizationResult
from report.formatting import items_text, money

"""Printer: turns an OptimizationResult into the text report."""
def build_report(result: OptimizationResult) -> str:
    lines = [f"Budget: {money(result.budget)}", f"Basket '{result.template.name}': {items_text(result.template.items.items())}", ""]
    if not result.baskets:
        lines.append("Not enough money to build a single basket.")
        lines.append(f"One basket costs at least {money(result.one_basket_cost)} in whole batches. "
                     f"Missing: {money(result.one_basket_cost - result.budget)}")
        return "\n".join(lines)
    lines += [f"Complete baskets: {len(result.baskets)}", "", "Shopping list:"]
    for batch, count in sorted(result.purchases.items(), key=lambda item: item[0].product):
        lines.append(f"  {count:>3} x {batch.product} (batch of {batch.quantity}) = {money(batch.price * count)}")
    lines += [f"  Total: {money(result.spent)}", "", "Baskets:"]
    by_extras = lambda basket: sorted(basket.extras.items())
    for extras, group in groupby(sorted(result.baskets, key=by_extras), key=by_extras):
        group = list(group)
        extra_text = f"+ {items_text(extras)}" if extras else "no extras"
        lines.append(f"  {len(group):>3} basket(s): {extra_text} (value {money(group[0].value)})")
    lines += ["", f"Money left: {money(result.money_left)}"]
    return "\n".join(lines)
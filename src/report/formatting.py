"""Formatting: helpers to write money values and item lists in the report."""
def money(value: float) -> str:
    return "R$ " + f"{value:,.2f}".translate(str.maketrans(",.", ".,"))

def items_text(items) -> str:
    return ", ".join(f"{quantity}x {product}" for product, quantity in items)
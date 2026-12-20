import json
from pathlib import Path
from models.basket_template import BasketTemplate
from models.batch import Batch
from models.product import Product

def _read(data_dir: Path, name: str) -> list[dict]:
    with open(data_dir/name, encoding="utf-8") as file:
        return json.load(file)

def _validate_batches(batches: list[Batch], products: dict[str, Product]) -> None:
    for batch in batches:
        if batch.product not in products:
            raise ValueError(f"batches.json: unknown product '{batch.product}'")
        if batch.quantity <= 0 or batch.price <= 0:
            raise ValueError(f"batches.json: quantity and price must be positive in {batch}")

def _validate_baskets(baskets: dict[str, BasketTemplate], batches: list[Batch]) -> None:
    buyable = {batch.product for batch in batches}
    for basket in baskets.values():
        missing = sorted(set(basket.items) - buyable)
        if missing:
            raise ValueError(f"baskets.json: '{basket.name}' uses products with no batch: {missing}")

"""Loader: reads products.json, batches.json and baskets.json and checks that every reference exists."""
def load(data_dir: Path) -> tuple[list[Batch], dict[str, BasketTemplate]]:
    products = {p["name"]: Product(**p) for p in _read(data_dir, "products.json")}
    batches = [Batch(**b) for b in _read(data_dir, "batches.json")]
    baskets = {b["name"]: BasketTemplate(**b) for b in _read(data_dir, "baskets.json")}
    _validate_batches(batches, products)
    _validate_baskets(baskets, batches)
    return batches, baskets
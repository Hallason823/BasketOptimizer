# Basket Optimizer

Calculates the maximum number of food baskets a budget can buy, purchasing products in whole batches (*fardos*). Surplus units are spread across the baskets as evenly as possible by value, and any leftover money is reported.

## Setup

Requires Python 3.10+.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Usage

1. Fill in the files in `data/`:

```json
// products.json - every product that can go into a basket
[{ "name": "rice_1kg", "type": "grain", "description": "White rice, 1 kg pack" }]

// batches.json - how each product is sold: units per batch and price of the whole batch
[{ "product": "rice_1kg", "quantity": 10, "price": 55.00 }]

// baskets.json - how many units of each product go into one basket
[{ "name": "standard", "items": { "rice_1kg": 2, "beans_1kg": 2, "milk_1l": 2 } }]
```

2. Run with the money available:

```bash
python src/main.py --budget 1500
```

| Option       | Description                                | Default            |
|--------------|--------------------------------------------|--------------------|
| `--budget`   | Money available (required)                 | -                  |
| `--basket`   | Basket name from `baskets.json`            | first basket       |
| `--data-dir` | Folder with the JSON files                 | `data/`            |

3. Read the report: number of complete baskets, how many batches of each product to buy, the surplus units each basket receives and the money left. If the budget is not enough for one basket, it shows how much is missing.

```
Complete baskets: 20

Shopping list:
    4 x beans_1kg (batch of 10) = R$ 319,60
    4 x milk_1l (batch of 12) = R$ 259,20
  ...
Baskets:
   12 basket(s): no extras (value R$ 66,97)
    8 basket(s): + 1x milk_1l (value R$ 72,37)

Money left: R$ 117,40
```

## Project Structure

```
data/              products.json, batches.json, baskets.json
src/
├── main.py        command line
├── models/        data classes
├── repository/    JSON loading
├── optimizer/     basket maximization and surplus distribution
└── report/        text report
```

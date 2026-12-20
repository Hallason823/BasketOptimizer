from argparse import ArgumentParser
from pathlib import Path
from repository.json_loader import load
from optimizer.basket_optimizer import optimize
from report.printer import build_report

"""Entry point: python src/main.py --budget 1500 [--basket standard] [--data-dir data]"""
def main() -> None:
    parser = ArgumentParser(description="Maximum number of food baskets a budget can buy.")
    parser.add_argument("--budget", type=float, required=True, help="money available, e.g. 1500.50")
    parser.add_argument("--basket", help="basket name from baskets.json (default: the first one)")
    parser.add_argument("--data-dir", type=Path, default=Path(__file__).resolve().parent.parent/"data")
    args = parser.parse_args()
    batches, baskets = load(args.data_dir)
    if args.basket and args.basket not in baskets:
        parser.error(f"unknown basket '{args.basket}', options: {', '.join(baskets)}")
    template = baskets[args.basket] if args.basket else next(iter(baskets.values()))
    print(build_report(optimize(template, batches, args.budget)))

if __name__ == "__main__":
    main()
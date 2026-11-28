import argparse
import sys
from pathlib import Path
import decimal

parser = argparse.ArgumentParser(description='Plot a one-line Unicode sparkline from whitespace-separated finite decimal numbers.')
parser.add_argument("file", nargs="?", help="Input file (default: standard input)")
args = parser.parse_args()
try:
    data = Path(args.file).read_text(encoding='utf-8-sig') if args.file else sys.stdin.read()
    values = [decimal.Decimal(v) for v in data.split()]
    if not all(v.is_finite() for v in values):
        raise ValueError('Values must be finite')
    if values:
        low, high = min(values), max(values)
        bars = '▁▂▃▄▅▆▇█'
        print(''.join(bars[int((v-low)*7/(high-low))] if high != low else bars[0] for v in values))
except (ValueError, OSError, ArithmeticError) as error:
    parser.exit(2, f"{error}\n")

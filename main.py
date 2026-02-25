import argparse
import csv
from collections import defaultdict


def read_rows(files):
    rows = []
    for path in files:
        with open(path, newline="", encoding="utf-8") as f:
            rows.extend(csv.DictReader(f))
    return rows


def average_gdp(rows):
    total = defaultdict(float)
    count = defaultdict(int)

    for r in rows:
        try:
            country = r["country"]
            gdp = float(r["gdp"])
            total[country] += gdp
            count[country] += 1
        except (KeyError, ValueError):
            pass

    result = []
    for country in total:
        result.append((country, round(total[country] / count[country], 2)))

    result.sort(key=lambda x: x[1], reverse=True)
    return result


def print_table(data):
    print("|", "-" * 4, "+", "-" * 22, "+", "-" * 11, "|", sep="")
    print(f"|{' ':<3} | {'country':<20} | {'gdp':>10}|")
    print("|", "-" * 4, "+", "-" * 22, "+", "-" * 11, "|", sep="")
    for i, (country, gdp) in enumerate(data, 1):
        print(f"|{i:<3} | {country:<20} | {gdp:>10.2f}|")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--files", nargs="+", required=True)
    p.add_argument("--report", required=True)
    args = p.parse_args()

    if args.report != "average-gdp":
        raise SystemExit("Use --report average-gdp")

    rows = read_rows(args.files)
    data = average_gdp(rows)
    print_table(data)


if __name__ == "__main__":
    main()
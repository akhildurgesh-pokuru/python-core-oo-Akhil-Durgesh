
import csv


def write_summary(sales, path):
    # Group sales by region
    totals = {}

    for sale in sales:
        region = sale["region"]
        amount = sale["amount"]

        totals[region] = totals.get(region, 0) + amount

    # Write regions in alphabetical order
    with open(path, "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["region", "total"])

        for region in sorted(totals):
            writer.writerow([region, totals[region]])

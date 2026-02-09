
import csv
import statistics
from pprint import pprint


# =========================
# FILE PATHS
# =========================

DATA_FILE = "../file/Sample - superstore.csv"
OUTPUT_FILE = "../output/report.txt"


# =========================
# FUNCTION 1
# =========================
def load_sales_data(filename):
    """
    Load Superstore CSV data into a list of dictionaries.
    Convert numeric fields to float for analysis.
    """

    data = []

    with open(filename, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            # Convert numeric values
            row["Sales"] = float(row["Sales"])
            row["Profit"] = float(row["Profit"])
            row["Quantity"] = int(row["Quantity"])

            data.append(row)

    return data


# =========================
# FUNCTION 2
# =========================
def total_sales_and_profit(data):
    """
    Calculate total sales and total profit.
    """

    total_sales = sum(item["Sales"] for item in data)
    total_profit = sum(item["Profit"] for item in data)

    return total_sales, total_profit


# =========================
# FUNCTION 3
# =========================
def average_order_value(data):
    """
    Calculate the average sales value.
    """

    sales_values = [item["Sales"] for item in data]
    return statistics.mean(sales_values)


# =========================
# FUNCTION 4
# =========================
def top_selling_products(data, top_n=5):
    """
    Find top selling products by total sales.
    """

    products = {}

    for item in data:
        product_name = item["Product Name"]
        products[product_name] = products.get(product_name, 0) + item["Sales"]

    sorted_products = sorted(
        products.items(),
        key=lambda item: item[1],
        reverse=True
    )

    return sorted_products[:top_n]


# =========================
# FUNCTION 5
# =========================
def write_report(output_file, total_sales, total_profit, avg_order, top_products):
    """
    Write analysis results to a text file.
    """

    with open(output_file, "w") as file:
        file.write("SUPERSTORE SALES REPORT\n")
        file.write("========================\n\n")

        file.write(f"Total Sales: ${total_sales:.2f}\n")
        file.write(f"Total Profit: ${total_profit:.2f}\n")
        file.write(f"Average Order Value: ${avg_order:.2f}\n\n")

        file.write("Top Selling Products:\n")
        for product, sales in top_products:
            file.write(f"- {product}: ${sales:.2f}\n")


# =========================
# MAIN PROGRAM
# =========================
def main():
    sales_data = load_sales_data(DATA_FILE)

    total_sales, total_profit = total_sales_and_profit(sales_data)
    avg_order = average_order_value(sales_data)
    top_products = top_selling_products(sales_data)

    write_report(
        OUTPUT_FILE,
        total_sales,
        total_profit,
        avg_order,
        top_products
    )

    print("Report generated successfully.")


if __name__ == "__main__":
    main()

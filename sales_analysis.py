import csv

total_sales = 0
total_orders = 0
product_sales = {}
region_sales = {}
monthly_sales = {}

with open("sales_data.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        sales = float(row["Sales"])
        product = row["Product"]
        region = row["Region"]
        month = row["Order_Date"][:7]

        total_sales += sales
        total_orders += 1

        product_sales[product] = (
            product_sales.get(product, 0) + sales
        )

        region_sales[region] = (
            region_sales.get(region, 0) + sales
        )

        monthly_sales[month] = (
            monthly_sales.get(month, 0) + sales
        )

print("\n========== SALES ANALYSIS REPORT ==========")

print("\nOverall Performance")
print("Total Sales:", total_sales)
print("Total Orders:", total_orders)
print("Average Order Value:", round(total_sales / total_orders, 2))

print("\nSales by Product")
for product, sales in product_sales.items():
    print(product, ":", sales)

print("\nSales by Region")
for region, sales in region_sales.items():
    print(region, ":", sales)

print("\nMonthly Sales")
for month, sales in monthly_sales.items():
    print(month, ":", sales)

print("\nTop Product:", max(product_sales, key=product_sales.get))
print("Top Region:", max(region_sales, key=region_sales.get))
print("Best Month:", max(monthly_sales, key=monthly_sales.get))

print("\n===========================================")
with open("sales_report.txt", "w") as report:
    report.write("SALES DATA ANALYSIS REPORT\n")
    report.write("==========================\n")
    report.write(f"Total Sales: {total_sales}\n")
    report.write(f"Total Orders: {total_orders}\n")
    report.write(
        f"Average Order Value: {round(total_sales / total_orders, 2)}\n"
    )

    report.write("\nSALES BY PRODUCT\n")
    for product, sales in product_sales.items():
        report.write(f"{product}: {sales}\n")

    report.write("\nSALES BY REGION\n")
    for region, sales in region_sales.items():
        report.write(f"{region}: {sales}\n")

    report.write("\nMONTHLY SALES\n")
    for month, sales in monthly_sales.items():
        report.write(f"{month}: {sales}\n")

print("\nReport saved successfully as sales_report.txt")

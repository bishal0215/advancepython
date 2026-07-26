import numpy as np

# Number of customers
customer_n = int(input("Enter the number of customers: "))

# Number of products
product_n = int(input("Enter the number of products for each customer: "))

customers = []

# Input data
for i in range(customer_n):

    print(f"\nEnter details for Customer {i + 1}")

    name = input("Enter customer name: ")

    product_names = []
    product_prices = []

    for j in range(product_n):

        product_name = input(f"Enter product {j + 1} name: ")
        product_price = float(
            input(f"Enter price of {product_name}: ")
        )

        product_names.append(product_name)
        product_prices.append(product_price)

    customers.append({
        "name": name,
        "products": product_names,
        "prices": product_prices
    })


# Display Bill
print("\n" + "=" * 60)
print(" " * 20 + "CUSTOMER BILL")
print("=" * 60)

for customer in customers:

    print(f"\nCustomer: {customer['name']}")

    print(f"{'Product':<30}{'Price':>15}")
    print("-" * 45)

    # Display products
    for i in range(product_n):

        print(
            f"{customer['products'][i]:<30}"
            f"{customer['prices'][i]:>15.2f}"
        )

    # Calculate total using NumPy
    prices = np.array(customer["prices"])
    total = np.sum(prices)

    print("-" * 45)
    print(f"{'Total Bill':<30}{total:>15.2f}")

print("\n" + "=" * 60)
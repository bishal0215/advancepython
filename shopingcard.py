import numpy as np

n = int(input("enter the number of customer"))

names = []
products = []

for i in range(n):
    print(f"Enter the customer name{i+1}")
    name = input("name:")
    names.append(name)

    product_price = []
    print(f"Enter the product details:")
    for j in range(4):
        
        product= float(input(f"Enter the price of product{j+1}: "))
        product_price.append(product)
    products.append(product_price)

products = np.array(products)

print("\n" + "="*90)
print("                                     product list")
print("="*90)
print(f"{'Name':<15}{'product1':>10}{'product2':>10}{'product3':>10}{'product4':>10}{'Total':>12}")
print("-"*90)

for i in range(n):
    total = np.sum(products[i])
    print(f"{names[i]:<15}"
            
            f"{products[i][0]:>8.1f}"
            f"{products[i][1]:>8.1f}"
            f"{products[i][2]:>10.1f}"
            f"{products[i][3]:>12.1f}"
            

            f"{total:>14.1f}"
    )
    

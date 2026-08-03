"""A store has recorded the daily sales of 5 product across 7 days of a week. sales data is present below:
120,135,150,145,160,170,180,#rice 
80,90,85,95,100,110,105,#oil
60,55,70,65,75,80,85 #sugar
200,210,205,220,230,240,250 #milk
150,145,160,170,180,190,200 #Bread
"""
"""
student tasks:
1.Display the shape of the array.
2. Calculate total sales for each product.
3. calculate total for each day.
4. find the product with the highest weekly sale.
5. find the day with the highest sale.
6. calculate the average sales of each product.
7. find all sales greater than 180.
8. increase all sales by 10%(festival promotion).
9. find products whose average sales exceed 150.
10. create a bonus array where every sale above 200 receive a bonus of 20"""

import numpy as np

sales_data = np.array([
    [120, 135, 150, 145, 160, 170, 180],  
    [80, 90, 85, 95, 100, 110, 105],     
    [60, 55, 70, 65, 75, 80, 85],        
    [200, 210, 205, 220, 230, 240, 250], 
    [150, 145, 160, 170, 180, 190, 200]   
])  
print("Shape of the array:", sales_data.shape)
totalsale_per_product = np.sum(sales_data, axis=1)
print("Total sales for each product:", totalsale_per_product)
totalsale_per_day = np.sum(sales_data, axis=0)
print("Total sales for each day:", totalsale_per_day)
highest_weekly_sale_product_index = np.argmax(totalsale_per_product)
highest_weekly_sale_product = ["Rice", "Oil", "Sugar", "Milk", "Bread"][highest_weekly_sale_product_index]  
print("Product with the highest weekly sale:", highest_weekly_sale_product)
highest_sale_day_index = np.argmax(totalsale_per_day)
highest_sale_day = ["Sunday","Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][highest_sale_day_index]
print("Day with the highest sale:", highest_sale_day)
average_sales_per_product = np.mean(sales_data, axis=1)
print("Average sales of each product:", average_sales_per_product)  
greater_than_180 = sales_data[sales_data > 180]
print("Sales greater than 180:", greater_than_180)
increased_sales = sales_data * 1.10
print("Sales increased by 10%:", increased_sales)
products_exceeding_150 = np.where(average_sales_per_product > 150)[0]
product_names = ["Rice", "Oil", "Sugar", "Milk", "Bread"]   
products_exceeding_150_names = [product_names[i] for i in products_exceeding_150]
print("Products whose average sales exceed 150:", products_exceeding_150_names)

bonus_array = np.where(sales_data > 200, 20, 0)
print("Bonus array (20 for sales above 200):", bonus_array)

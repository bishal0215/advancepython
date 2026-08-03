import numpy as np

highest_sale_day_index = 5
highest_sale_day = ["Sunday","Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][highest_sale_day_index]

average_sales_per_product= [500,455,43,58,900,90,699]
products_exceeding_150 = np.where(average_sales_per_product > 150)[0]
product_names = ["Rice", "Oil", "Sugar", "Milk", "Bread"] [products_exceeding_150]
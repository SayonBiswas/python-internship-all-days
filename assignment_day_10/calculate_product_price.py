"""
************************* Python internship 2025 *****************************
************************* Assignment Day- 10 **********************************

Problem statement: 
You are given two lists, 
1- product_quantities: the number of units of each product.
2- prices: the price per unit of each product.

Write a Python program using list comprehension and aggregation (like sum) to calculate the total cost of all products.

sample input:
product_quantities = [13, 5, 6, 10, 11]
prices = [1.2, 6.5, 1.0, 4.8, 5.0]

sample output:
Total = 157.1
"""

product_quantities = [float(i) for i in input("Enter the quantities with comma: ").split(",")]
print(product_quantities)

prices = [float(j) for j in input("Enter the prices with comma: ").split(",")]
print(prices)

result = sum([product_quantities[k] * prices[k] for k in range(len(product_quantities))])
print(f"Total cost of all the products is {result}")


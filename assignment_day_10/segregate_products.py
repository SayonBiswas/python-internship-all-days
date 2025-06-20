"""
************************* Python internship 2025 *****************************
************************* Assignment Day- 10 **********************************

Problem statement: 
Given a list of products where each product is represented as a dictionary with keys "name" and "price",
write a Python function to print the names of all products that have a price greater than 10.

sample input:
products = [
    {'name': 'orange', 'price': 20},
    {'name': 'apple', 'price': 8},
    {'name': 'banana', 'price': 10},
    {'name': 'kiwi', 'price': 30}
]

sample output:
kiwi
orange
"""

def list_input(li, size):
    for i in range(size):
        name = input("Enter the product name: ")
        price = int(input("Enter the product price: "))
        li.append({'Name': name, 'Price': price})
    
    return li

def product_name(li, size):
    product_list = []
    
    for i in range(size):
        if li[i]['Price'] > 10:
            product_list.append(li[i]['Name'])
    
    return product_list

products = []
size = int(input("Enter the number of products: "))
list_input(products, size)
print(products)

print(f"Product names with prices greater than 10 is/are {product_name(products, size)}")


from fastapi import FastAPI, Request, HTTPException
from typing import List

app = FastAPI()

# This is the filename where we will store each calculation (like a basic database)
FILE_NAME = "history.txt"

@app.post("/calculate/")
async def calculate(request: Request):
    # Extract JSON data from the request body
    data = await request.json()

    # Extract input values: two numbers and the operation to perform
    num1 = data.get("num1")
    num2 = data.get("num2")
    operation = data.get("operation")

    # Initialize result variable to store the outcome of the operation
    result = None
    
    """
    TODO: Implement the calculation logic
    - If the operation is "add", add num1 and num2
    - If "subtract", subtract num2 from num1
    - If "multiply", multiply them
    - If "divide", divide num1 by num2 (handle division by zero)
    """

    try:
        no1 = float(num1)
        no2 = float(num2)
    except(TypeError, ValueError):
        return {"error" : "Invalid Input"}
    
    if operation == "add":
        result = no1 + no2
    elif operation == "subtract":
        result = no1 - no2
    elif operation == "multiply":
        result = no1 * no2
    elif operation == "divide":
        if no2 == 0:
            return {"error" : "Division not possible by 0"}
        else:
            result = no1 / no2
    else:
        return {"error" : "Invalid operation, give add, subtract, multiply, divide"}

    
    # TODO: Save the calculation to a text file
    # Each line should be in the format: num1,num2,operation,result
    # For example: 10,5,add,15

    with open("history.txt", "a") as file:
        file.write(f"{no1}, {no2}, {operation}, {result}\n")
    
    return {"result": result} # Return the result of the calculation



@app.get("/history/")
def get_history():
    calculation_history = []

    # TODO: Read the "history.txt" file and return all records as a list
    # Each record should be converted into a dictionary with keys: num1, num2, operation, result

    """
    Example output:
    [
        {"num1": 10.0, "num2": 5.0, "operation": "add", "result": 15.0},
        {"num1": 20.0, "num2": 4.0, "operation": "divide", "result": 5.0}
    ]
    """

    try:
        with open("history.txt", "r") as file:
            for line in file:
                calculation_history.append(line.strip())
    except FileNotFoundError:
        return {"Please give input"}

    return calculation_history  # List of all past calculations

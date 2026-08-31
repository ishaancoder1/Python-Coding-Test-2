'''
Function Calculator
Build a calculator that uses a separate function for each operation. The user picks an operation and enters two numbers. Your program handles invalid input and division by zero without crashing.

What you need to use
------------------------------------------------------------------------
1.  def and return     →  define 4 functions: add, subtract, multiply, divide
2.  try/except         →  catch ZeroDivisionError and ValueError without crashing
3.  float(input())     →  to read numbers from the user
4.  return values      →  each function must return the correct result
------------------------------------------------------------------------

What you'll be marked on
------------------------------------------------------------------------
1.  4 functions defined — add, subtract, multiply, divide        →  10 marks
2.  Each function returns the correct result for any two numbers →  10 marks
3.  ZeroDivisionError caught and prints a clear message          →  10 marks
4.  ValueError caught for non-number input                       →   5 marks
5.  Program runs without any errors                              →   5 marks
========================================================================
Total  →  40 marks
========================================================================

'''

def add(a, b):
    return a+b

def subtract(a, b):
    return a-b

def divide(a, b):
    try:
        result = a/b
    except ZeroDivisionError:
        return("You cannot divide by zero")
    return result

def multiply(a, b):
    return a * b

print("Function Calculator")

try:
    num1 = float(input("Enter a number: "))
    num2 = float(input("Enter another number: "))
except ValueError:
    print("Invalid input. Please enter a valid number")

operation = input("Type 1 for Addition, 2 for Subtraction, 3 for Multiplication, or 4 for Division")

if operation == "1":
        result = add(num1, num2)
elif operation == "2":
        result = subtract(num1, num2)
elif operation == "3":
        result = multiply(num1, num2)
elif operation == "4":
        result = divide(num1, num2)

print(f"Result: {result}")

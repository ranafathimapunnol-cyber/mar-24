#codepython
def add(a, b):
    return a + b
def subtract(a, b):    return a - b
def multiply(a, b):    return a * b
def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b
def power(a, b):
    return a ** b
def modulus(a, b):
    if b == 0:
        raise ValueError("Cannot modulus by zero")
    return a % b
def floor_divide(a, b):
    if b == 0:
        raise ValueError("Cannot floor divide by zero")
    return a // b
def main():
    print("Addition:", add(5, 3))
    print("Subtraction:", subtract(5, 3))
    print("Multiplication:", multiply(5, 3))
    print("Division:", divide(5, 3))
    print("Power:", power(5, 3))
    print("Modulus:", modulus(5, 3))
    print("Floor Division:", floor_divide(5, 3))  
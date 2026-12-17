def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("ห้ามหารด้วยศูนย์")
    return a / b

def power(a, b):
    return a ** b

def modulo(a, b):
    if b == 0:
        raise ValueError("ห้ามหารด้วยศูนย์")
    return a % b

def average(numbers):
    if not numbers:
        raise ValueError("list ว่าง")
    return sum(numbers) / len(numbers)

def factorial(n):
    if n < 0:
        raise ValueError("ห้ามใส่เลขติดลบ")
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

def factorial(n):
    if n < 0:
        raise ValueError("ห้ามใส่เลขติดลบ")
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

def factorial(n):
    if n < 0:
        raise ValueError("ห้ามใส่เลขติดลบ")
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

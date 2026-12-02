def add(a, b):
    return a + b

def multiply(a, b):
    return a * b

def divide(a, b):
    """Деление a на b с проверкой нуля."""
    if b == 0:
        raise ValueError('Division by zero')
    return a / b

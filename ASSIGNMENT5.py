
from functools import wraps

def output_decorator(operation):
    def decorate(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            result = func(*args, **kwargs)

            print("-------------------------")
            print("Operation:", operation)
            print("Input:", args, kwargs)
            print("Output:", result)
            print("-------------------------")

            return result
        return wrapper
    return decorate


@output_decorator("Addition")
def add(a, b):
    return a + b


@output_decorator("Multiplication")
def multiply(a, b):
    return a * b


add(9, 9)
multiply(4, 3)

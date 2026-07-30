# Function Decorator
def my_decorator(func):

    def wrapper(*args, **kwargs):
        print("--> Before executing function")
        result = func(*args, **kwargs)
        print("--> After executing function")
        return result

    return wrapper


@my_decorator
def say_hello(name):
    print(f"Hello, {name}!")


say_hello("Alice")
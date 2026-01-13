#decorator:
#very important:...
#Extra features adding
def greet_decorator(func):
    def wrapper():
        print("Hello, this is before the function")
        func()
        print("This is after the function")
    return wrapper   

@greet_decorator
def say_hello():
    print("Hello from the original function")

say_hello()

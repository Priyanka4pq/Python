# decorators vo fn. hote hai jo dusre fn. ko change 
# krke return krte hai.

# A decorator is a fn. that takes another fn. as an argument and 
# returns a new fn. that modifies the behaviour of the original fn.


# print("decorator")

# - *args → Accepts any number of positional arguments and stores them in a tuple.
# - **kwargs → Accepts any number of keyword arguments and stores them in a dictionary.

# def greet(fx):
#     def mfx():
#         print("Good Morning")
#         fx()
#         print("Thanks for using this fn.")
#     return mfx


# @greet
# def helo():
#     print("helo priyanka")

# helo()

# greet(helo)()   ->  @greet lga kr ye krne ki jrurat nhi pdti
# So, @greet is simply a shortcut for: helo = greet(helo)

# def greet1(fx):
#     def mfx(*args, **kwargs):
#         print("Good Morning")
#         fx(*args, **kwargs)
#         print("Thanks for using this fn.")
#     return mfx


# @greet1
# def add(a,b):
#     print(a+b)

# add(2,3)

# @greet1 means -> add = greet1(add)



import logging

logging.basicConfig(level=logging.INFO)

def log_function_call(func):
    def decorated(*args, **kwargs):
        logging.info(f"Calling {func.__name__} with args={args}, kwargs={kwargs}")

        results = func(*args, **kwargs)

        logging.info(f"{func.__name__} returned {results}")

        return results

    return decorated


@log_function_call
def my_function(a, b):
    return a + b


print(my_function(5, 3))
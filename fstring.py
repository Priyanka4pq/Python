
# letter = "hey my name is {} and I'm from {}"
# country = "india"
# name = "priyanka"
# print(letter.format(name, country))


# letter = "hey my name is {1} and I'm from {0}"
# country = "india"
# name = "priyanka"
# print(letter.format(country, name))


# name = "priyanka"
# country = "india"
# print(f"Hey my name is {name} , i'm from {country}")
# print(f"Hey my name is {name} , i'm from {country}")

# price = 40.02342
# print(f"price is {price: .2f} ruppees")


# print(f"price is {2*30}")
# print(type(f"price is {2*30}"))






# DOCSTRING

def square(n):
    '''Takes in a number n, returns the square of n'''
    print(n*n)
square(5)

print(square.__doc__)


# docstring sirf fn. ke next line main aa skta hai , ye comment nhi hai.
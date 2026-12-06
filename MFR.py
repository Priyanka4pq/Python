# cube = lambda x:x*x*x

# l = [1,2,3,4,5,6]
# newl = []
# for i in l:
#     newl.append(cube(i))

# USING MAP -> map() takes two arguments: map(function, iterable), list() converts the result into a list.
# newl = list(map(cube,l))
# newl = list(map(lambda x:x*x*x,l))

# print(newl)



# USING FILTER -> filter() checks every element of the list.

# def filter_fn(x):
#     return x>4

# l = [2,5,6,8,9,1,3]
# print(list(filter(filter_fn,l)))


# fn. ko jo fn. as a argument le leta hai vo higher order fn. hota hai. 
# A higher-order function is a function that accepts another function as an argument or returns a function as its result.



# reduce() - reduce(function, iterable), reduce(function, iterable)

from functools import reduce

numbers = [1,2,3,4,5]
def mysum(x,y):
    return x+y

print(reduce(mysum,numbers))
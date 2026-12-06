# lambda fn. is a small anonymous fn. without a name. it is defined using lambda keyword.

# def double(x):
#     return(x*2)

# double = lambda x:x*2
# cube = lambda x:x*x*x
# quard = lambda x:x*x*x*x

# avg = lambda x,y: (x+y)/2
# add = lambda x,y: x+y

# print(double(5))
# print(cube(5))
# print(quard(2))

# print(avg(4,6))
# print(add(4,6))


def appl(fn, value):
    return 6 + fn(value)

cube = lambda x:x*x*x

print(appl(cube,2))
# local variable can be destroy but global can't means there value can't be changed.
# x =4
# print(x)    # global variable

# def hello():
#     x = 6
#     print("helo priyanka")
#     print(x)    # local variable

# print(x)
# hello()
# x = 10
# print(x)




x = 1

def hello():
    global x    # it says change value of x.
    x = 2   # assigns new value of x.
    print(x)
    y = 5
    print(y)


print(x)  # print 1 becoz fn. call hone se phle ye execute hua hai
hello()
print(x)  # print 2 fn. call hone ke baad execution hua hai.

# print(y)  this will cause an error because y is local variable and is not accessible outside of the fn.
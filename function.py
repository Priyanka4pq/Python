# built-in functions are defined and pre-coded in python. Some examples of built-in functions are as follows: - min(), max(), len(), sum(), type(), range(), list(), tuple(),etc.


# WITHOUT FUNCTION
# a = 4
# b = 5
# gmean = (a+b)/(a*b)
# print(gmean)

# using function
# def calculateMean(a,b):   #def is a user-defined function
#     gmean = (a+b)/(a*b)
#     print(gmean)

# def greater(a,b):
#     if(a>b):
#         print("1st is >")
#     elif(a==b):
#         print("equal =")
#     else:
#         print("2nd is >")

# def isLesser(a,b):
#     pass            #pass means ye function main baad main aakr complete krungi , koi error mt create krna

# a = 41
# b = 50
# calculateMean(a,b)
# greater(a,b)

# c = 21
# d = 20
# calculateMean(c,d)
# greater(c,d)








#  passing arguments to function

# def avg(a=2,b = 3):
#     print("avg. is : ",(a+b)/2)

# avg(a =3,b =5)
# avg(b=9)
# a=2 -> default argument, b -> non default argument


# def name(fname, mname="abc", lname="dcv"):
#     print(type(name))
#     print("hello ", fname, mname, lname)

# name("priyanka","bnm","dfg")




# def average(*number):   #here *number acts as array/vector
#     print(type(number))
#     sum =0
#     for i in number:
#         sum += i
#     print("avg. is : ",sum/len(number))

# average(2,3,4,5)



# def name(**name):
#     print("Hello,", name["mname"], name["lname"], name["fname"])

# name(mname = "jkffffdrf", lname ="qwer", fname ="lkpok")


# def name1(**name1):
#     print(type(name1))
#     print("hello", name1["fname"], name1["mname"], name1["lname"])

# name1(fname="a", mname="b", lname="c")




# def average(*number):   #here *number acts as array/vector
#     print(type(number))
#     sum =0
#     for i in number:
#         sum += i
#     # print("avg. is : ",sum/len(number))
#     return sum/len(number)

# c = average(2,3,4,5)
# print(c)
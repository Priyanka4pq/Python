# tupl = (1,2,3,4,23,12,65,"green",True)
# print(tupl)
# print(len(tupl))
# # tupl.sort()  tuples do not have a sort() method because tuples are immutalble 


# result = sorted(x for x in tupl if type(x)==int)
# print(result)

# print(type(tupl),tupl[1:4])

# if 3 in tupl:
#     print("yes")
# else:
#     print("no")




#  METHODS IN TUPLE

#note -> tuples are immutable, hence if you want to add, remove, or change tuple itmes, then first you must convert the tuple to a list. Then perform operations on that list and change it to tuple.



# countries = ("india","spain","japan","russia","germany")
# print(type(countries))
# temp = list(countries)
# print(type(temp))

# temp.append("ukraine")
# print(temp)
# temp.pop(3)
# print(temp)


# countries = tuple(temp)
# print(countries)


# letters1 = ("a","b","b","b","c","d")
# letters2 = ("E","f","g","h")
# alpha = letters1+letters2
# print(alpha)

# print("count of b is : ", letters1.count("b"))

# result = all(x.islower() for x in letters2)
# print(result)



number = (1,2,3,3,3,14,45,6,7,8,9,10)
res = number.count(3)
print(res)
res = len(number)
print(res)
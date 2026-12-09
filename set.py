# s = {20,3,2,3,4,15,3}
# print(s)

# set avoid duplicates

# info = {"priyanka", 22 , "unemployed","still scrolling endless reels", "wants to get successfull","but never tries"}
# print(info)
# print(type(info))

# name = {"he","gi"}
# name = {""}
# name1 = set()
# print(type(name1))
# print(type(name))

# for i in info:
#     print(i)



# SET METHODS IN PYTHON


# union() and update()
# cities = {"tokyo","berlin","delhi","seoul","madrid"}
# cities2 = {"kabul","tokyo","madrid","europe"}
# cities3 = cities.union(cities2)
# print(cities3)
# print(cities)

# cities.update(cities2)
# print(cities)



# cities = {"tokyo","berlin","delhi","seoul","madrid"}
# cities2 = {"kabul","tokyo","madrid","europe"}
# cities3 = cities.intersection(cities2)
# print(cities3)
# # print(cities)

# cities.intersection_update(cities2)
# print(cities)


cities = {"tokyo","berlin","delhi","seoul","madrid"}
cities2 = {"kabul","tokyo","madrid","europe"}
cities3 = cities.difference(cities2)
print(cities3)


# cities = {"tokyo","berlin","delhi","seoul","madrid"}
# cities2 = {"kabul","tokyo","madrid","europe"}
# # isdisjoint means both set has no elements in commonn
# print(cities.isdisjoint(cities2))


# the superset() method checks if all the items of a particular set are presenet in the original set. it returns true if all items are present, else it returns false.

# cities = {"tokyo","berlin","delhi","seoul","madrid"}
# cities2 = {"kabul","tokyo","madrid","europe"}
# print(cities2.issuperset(cities))
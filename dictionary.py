# dictionaries are oredered collection of data items


# dic = {
#     "priyanka":"unemployed",
#     "tea":"coffee",
#     32:"priyanka",
#     21:"rahul",
#     12:"neha"
# }


# print(dic["priyanka"])
# print(dic["tea"])
# print(dic[32])  # throws error when key is not present
# print(dic)
# print(dic.get(32))  # throws none when key is not present
# print(dic.get(34))  # throws none as the key is not present
# print(dic.keys())  # get all keys


# for key in dic.keys():
#     print(dic[key])  #give values of every key

# # or
# print(dic.values())  #give all values of keys
# print(dic.items())  # gives key-value pair


# for key, value in dic.items():
#     print(f"the corresponding to the key {key} is  {value}")




# METHODS OF DICTIONARY

# update
emp1 = {
    122:23,
    234:34,
    456: 32,
    512: 98,
    541: 54
}
emp2 = {
    222: 67,
    566: 90
}

# emp1.update(emp2)  #emp1 main emp2 ka sara data aa jayega
# print(emp1)


# emp1.clear()    #emp1 pura clear ho jayega O/P = {}
# print(emp1)

# empt = {}
# print(empt)

# emp1.pop(512)
# print(emp1)

# emp1.popitem()    # removes last one
# print(emp1)

# del emp1        // delete entire emp1
# print(emp1)

# del emp1[122]    // remove 122 key only
# print(emp1)
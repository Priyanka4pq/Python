
# l = [3,4,5,"abcd","b",True]
# print(l)
# print(type(l))
# print(l[0])
# print(l[5])
# print(l[-3])
# print(l[5-3])


#  list are mutable means we can change it, add or remove elements from it

# if "fa" in l:
#     print("true")
# else:
#     print("false")


# if "bc" in "abcd":
#     print("true")
# else:
#     print("false")


# print(l)
# print(l[:])
# print(l[:-1])
# print(l[:len(l)-1])
# print(l[1:-2])
# print(l[1:6:2])
# print(l[-2:])  #start from 4 th index





#  LIST COMPREHENSION

# lst = [i for i in range(10)]
# print(lst)

# lst = [i*i for i in range(11)]
# print(lst)

# lst = [i*i for i in range(11) if i%2 == 0]
# print(lst)

# lst = [i**i for i in range(11) ]
# print(lst)




# LIST METHODS

l = [1,2,23,4,5,16,4,4,7,8,9]
# print(l)
# l.append(10) # add 10 at the last
# print(l)

# l.sort()   # sort in ascending order
# print(l)

# l.sort(reverse = True)   # sort in descending order
# print(l)

# print(l.index(23))  # gives element index

# l.insert(1,31)
# print(l)
# print(len(l))
# print(type(l))

# print(l.count(4))

# m = [23,234,4563]
# k = l+m
# print(k)
# print(l)


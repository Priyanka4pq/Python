# a = 33031
# b = 3303
# print("A") if a>b else print("=") if a==b else print("B")

# c = 10 if a>b else 0
# print(c)



# ENUMERATE FUNCTION

# marks = [12,23,34,45,56,67,78,89,90]
# index = 0
# for i in marks:
#     print(i)
#     if index == 3:
#         print("Hello Priyanka")
#     index += 1



# enumerate fn.  - it is a built-in fn. that allows you to loop over a sequence

# for index, i in enumerate(marks):
#     print(i)
#     if(index == 3):
#         print("hello , priyanka")


fruits = ["apple","mango","litchi","guava","kiwi"]
for index,fruit in enumerate(fruits):
    print(index,fruit)

# here index main index no. hai and fruit main fruits name, if hm write krenge fruit,index then fruit main index no. aa jayega and index main fruits name aa jayenge.


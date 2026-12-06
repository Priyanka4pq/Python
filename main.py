# print("Hello World")
# print(8)
# print(8*3)

# # escape sequence character , to print in a new line
# print("Hi , my name is\nPriyanka")

# # escape double quotes acts as a single character \" =  "
# print("Hi, my \"name\"\nPriyanka")

# # separator
# print("Hi", 8,9 ,sep="++")



# ---------------------------------------------------------- 

# VARIABLES

# a = 8
# b = True
# c = 8.9
# d = "Priyanka"
# e = None

# print(a,type(a))
# print(b,type(b))
# print(c,type(c))
# print(d,type(d))
# print(e,type(e))



# -----------------------------------------------------------

# LIST -- square bracket, can define list inside list and can be of any data type. it is mutable.
# list = [2,"priyanka", 8.9, True, [1,2,3],["hi","hello"]]
# print(list)


# # TUPLE -- open bracket, can define tuple inside tuple and can be of any data type. It is immutable.
# tuple = (("priyanka","hello"), 8.9, True)
# print(tuple)

# # dictionary -- curly bracket, can define dictionary inside dictionary and can be of any data type. It is mutable.
# dict ={"name":"priyanka", "age": 22, "isStudent": True,}
# print(dict)



# CALCULATOR

# a=5
# b=9
# print("a is : ", a, "\nb is : ", b, "\nsum is : ",a+b)
# print("a is : ",a, "\nb is : ",b, "\ndiff is :", a-b)
# print("a is : ",a, "\nb is : ",b, "\mul is :", a*b)
# print("a is : ",a, "\nb is : ",b, "\ndiv is :", a/b)
# print("a is : ",a, "\nb is : ",b, "\nrem is :", a%b)
# print("a is : ",a, "\nb is : ",b, "\npow is :", a**b)


# TYPECASTINGGGGGGGGGGGGGGGGGGGG - conversion of one data type into other.
# 2 types of typecasting: explicit and implicit

# a ="1"
# b ="2"
# c = "priyanka"
# d = " prajapati"
# print(a+b)
# print(int(a)+int(b))  #Explicit type casting - hm convert kr rhe hai
# print(c+d)

# implicit type casting-

# a = 8
# b = 1.1
# print(a+b)



# TAKING INPUT FROM USERS

# a = input()
# print("my name is : ",a)

# b = input("Enter your name : ")
# print("my name is :",b)

# c = int(input("Enter 1st no. : "))  #input() by default gives string, so we have to type convert it
# d = int(input("Enter 2nd no. : "))
# print(int(c) + int(d))  # or
# print(c+d)



# -----------------------------------------------------------

# STRINGSSSSSSSSSSSSSSSSS
# name = "Priyanka"
# clg = "aravali"
# school = "sbm"
# print("my name is : ", name, "\nand clg is : ",clg)

#to incluce multiple lines or paragraph use 3 times double or single quotes
# fruits = """HI, my favourite fruite is 'mango'
# and yours ???
# Mine is "apple"
# """
# print(fruits)
# print(fruits[0])
# print(fruits[1])
# print(fruits[2])
# print(fruits[3])
# print(fruits[4])

# using for loop to print all characters .
# for character in name:
#     print(character)

# # for fruits
# for phal in fruits:
#     print(phal)


# -----------------------------------------------------------

# SLICING IN STRINGS

# name = "rahul"
# # print(len(name))
# print(name[0:78])
# print(name[1:4])
# print(name[2:])
# print(name[:2])
# print(name[0:-1])  #means len(name)-1 => 5-1 =4
# print(name[-2])





# -------------------------------------------------------------

# String methods in python - strings are immutable

# a = "Priyanka"
# print(len(a))
# print(a[3])
# print(a[:4])

# print(a.upper())
# print(a.lower())

# b = "mjdJKHKJCHKJKlksddhh"
# print(b.upper())
# print(b.lower())

# c = "kjssdfkj@@@"   # rstrip() removes any trailing characters
# print(c.rstrip("@"))

# d = "dog"
# print(d.replace("dog","cat"))  
# replace() it replace dog with cat 


# e = "priyanka is is is a gOod Girl a"
# print(e.split(" "))
# #  capitalize() method turns only the the first character of the string to uppercase rest remains same
# print(e.capitalize())
# print(e.center(80))  # moves to the center
# print(len(e.center(80)))
# print(len(e))

# print(e.count("is")) #count kro nd tell is kitni baar aa rha hai

# print(e.endswith("a")) #gives true as sentence ends with a
# print(e.endswith("ji")) #gives false
# print(e.endswith("is",7,14))  # range from 7 to 14

# print(e.find("is"))   #gives "is" index if "is" is not present then gives -1.
# print(e.find("dfg"))


# f = "kshf290fjse"
# g = "jkdhfkj"
# print(f.isalnum())  #means is AlphaNumeric..(containing both strings and numbers)
# print(g.isalnum())

# print(g.isalpha())  #contains only alphabet (a-z) - (A-Z)
# print(f.isalpha())
# print(g.islower())   # checks if characters are in lowercase or not.

# print(f.isprintable()) 
# # isprintable() method returns true if all values within the given range is printable, if not, then return false.

# h = "drfh\n"
# print(h.isprintable())

# a = "     "
# print(a.isspace())  #check if there is space or not


# b = "Hello , uyzz My Name Is Guess?"
# print(b.istitle())  #checks each word's 1st letter is capitalized

# print(b.startswith("Hello"))

# print(b.swapcase())  #change lower to upper and vice versa

# print(b.title())   # convert into title, (each 1st word capitalize)




































































































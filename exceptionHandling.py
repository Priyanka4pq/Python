# a = input("enter the no. : ")
# print(a)
# try:
#     for i in range(1,11):
#         print(f"{int(a)} X {i} = {int(a)*i}")
# except:
#     print("Invalid Input!")


# try:
#     for i in range(1,11):
#         print(f"{int(a)} X {i} = {int(a)*i}")
# except Exception as e:
#     print(e)
# print("hello guysss")



# try:
#     num = int(input("Enter an Integer: "))
#     a = [3,4]
#     print(a[num])
# except ValueError:
#     print("No. is not an integer.")
# except IndexError:
#     print("Index Error")



# try:
#     l = [1,2,3,4]
#     i = int(input("Enter the index: "))
#     print(l[i])
# except:
#     print("some error occured")



# the finally code block is also a part of exception handling. when we handle exception using the 
# try and except block,we can include a finally block at the end. The finally block is always
# executed, so it is generally used for doing the concluding tasks like closing file resources or closing
# database connection or may be ending the program execution with a delightful message.


# def func():
#     try:
#         l = [1,2,3,4]
#         i = int(input("Enter no. : "))
#         print(l[i])
#     except:
#         print("some error occured")
#     # return 0
#     finally:
#         print("I am always executed")


# func()




# try:
#     n = int(input("Enter no. : "))
#     for i in range(1,11):
#         print(f" {n} X {i} = {n*i}")
# except Exception as e:
#     print(e)
# finally:
#     print(f"table of {n}")







# CUSTOM ERRORS

a = input("Enter any value b/w 5 and 9 : ")
if a == "quit":
    print("you enter quit")
elif( a<5 or a>9):
    raise ValueError("No. should b/w 5 and 9")


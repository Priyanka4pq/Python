# FOR LOOP 

# for i in range(1,23):  # print 1 to 20
#     print(i*2)

# for i in range(5):
#     print(i)

# for i in range(2,42,2):
#     print(i)


# list = ["apple", "banana","seb","santra","chiku","naspati"]
# for fruits in list:
#     print(fruits)
#     for char in fruits:
#         print(char)



# name = "priyanka"
# for i in name:
#     print(i)
#     if(i == "y"):
#         print("this is y")





# NOTE----

# hm else ko if ke alwa for and while loop ke saath bhi use kr skte hai,
# else bloack tbhi execute hoga jb for or while loop bloack ka execution finish ho gya hoga.
# if loop break hoga toh else block run nhi krega, eg:

# for i in range(6):
#     print(i)
#     if i==4:
#         break
# else:
#     print("execution finished")


# execute else block

# for i in range(6):
#     print(i)
# else:
#     print("execution finished")



# for x in range(5):
#     print(f"iteration no. {x} in for loop")
# else:
#     print("oaky")




# WHILE LOOP 

# i =1
# while(i<40):
#     print(i)
#     i+=1

# i = 1
# while(i<20):
#     if(i == 10):
#         break
#     print(i)
#     i += 1

# i = int(input("Enter the no."))
# while(i<20):
#     print("he")
#     i = int(input("Enter the no."))
#     print(i)

# print("done")


# count = 5
# while(count >0):
#     print(count)
#     count -= 1
# else:
#     print("I am done with you")





# i=0
# while(i<7):
#     print(i)
#     i+=1
# else:
#     print("finished executionnn")

# i=0
# while(i<7):
#     print(i)
#     if i==3:
#         break
#     i += 1
# else:
#     print("okay")










# for i in range(1,12):
#     print("5 X ",i," = ",5*i)
#     if(i == 10):
#         break
# print("loop ko chor kr nikl gya")


# for i in range(1,101,1):
#     print(i, end=" ")
#     if(i==50):
#         break
#     else:
#         print("MISSISSIPPI")
# print("thankyou")




# for i in range(1,101,2):
#     print("i is : ",i, end = " ")
#     if(i==60):
#         continue
#     else:
#         print("I'm done!!!")
#         print("okay")



# fruits = ["apple","seb","banana","guava","litchi"]
# result = [i for i in fruits if(i == "apple")]
# print(result)
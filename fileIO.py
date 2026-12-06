#   before we can perform any operation on a file, we must open it. 
#- open() - it takes two arguments: name of the file and the mode in which it opened. mode is r- reading, w- writing, a- appending.


# f = open('myfile.txt', 'r')   # it just open this file and don't show content

# # for content we need to use read()

# text = f.read()   # it prints inner text
# print(text)
# f.close()




# WRITING A FILE

# f = open("abc.txt", 'w')   # create a new file and write in it.
# f.write("hello yrr!")
# f.close()


# APPEND A FILE

# f = open("abc.txt", "a")
# f.write(" again!!!")
# f.close()


# USING WITH statement
# we can use the with stmt. to automatically close the file after you are done with it. it does not require f.close() stmt.

# with open("myfile.txt","a") as f:
#     f.write("hey again you python!!!")








# f = open("myfile.txt","r")
# i = 0
# while True:
#     line = f.readline()
#     if not line:
#         break
#     i = i+1

#     marks = line.strip().split(",")
#     m1 = int(marks[0])
#     m2 = int(marks[1])
#     m3 = int(marks[2])
#     print(f"Marks of student {i} in maths is: {m1*2}")
#     print(f"Marks of student {i} in English is : {m2*2}")
#     print(f"Marks of student {i} in SST is : {m3*2}")
#     print(line)

# f.close()



# # strip() - removes extra whitespace, including the newline character "\n".
# # split("/") - separates marks using commas. and return a list
# # while True -  runs an infinite loop
# # readline() reads one line at a time from the loop.
# # eg. First iteration reads: 80,75,90
# # Second iteration reads: 85,88,92


# # if not line:
#     # break
#     # This checks whether the file has any more lines to read.
# # - If a line exists, continue.
# # - If no line exists (EOF – End Of File), stop the loop using break.



# WRITELINES()

# f = open("myfile2.txt","w")
# lines = ["line 1\n","line 2\n", "line 3\n"]
# f.writelines(lines)
# f.close()

# Important: If the file doesn't exist, Python creates it. If it already exists, its previous content will be erased.
# - writelines() is a file method.
# - It writes all the strings from the list into the file.
# - It does not automatically add new lines.
# That's why we added \n to each string ourselves.
# If you want to read and append in the same file, use "a+".

# f = open("myfile2.txt" , "a+")
# fruits = ["apple\n","banana\n","litchi\n","grapes\n"]
# f.writelines(fruits)
# f.seek(0)
# text = f.read()
# print(text)
# f.close()




# seek() and tell() function

# with open("myfile2.txt", "r") as f:
#     print(type(f))
#     f.seek(10)  # The file pointer moves to position 10.
#     print(f.tell())   # jha tk seek hoga vha tk no. bta dega. 	Tells you the current position of the file pointer , in bytes(kha pr hai abhi hm)

#     data = f.read(5)
#     # read(5) means read the next 5 characters from the current file pointer position.
#     print(data)




# truncate()

with open('sample.txt','w') as f:
    f.write("hello world!")
    f.truncate(2)

with open("sample.txt","r") as f:
    print(f.read())
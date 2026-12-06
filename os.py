#  os module is a built-in module in python.

import os

# if(not os.path.exists("date")):
#     os.mkdir("date")

# if(not os.path.exists("abc")):
#     os.mkdir("abc")


# for i in range(1,101):
#     os.mkdir(f"date/day_{i}")
#     os.mkdir(f"abc/dc_{i}")



# to rename a file/folder name


# for i in range(1,101):
    # os.rename(f"date/day_{i}", f"date/Day_{i}")
    # os.rename(f"date/Day_{i}", f"date/day {i}")

# for i in range(1,101):
#     os.rename(f"data/Day{i}", f"data/Tutorial{i}")






# os.listdir("date")   ye batata hai ki date ke andr kon kon se folders hai

folders = os.listdir("date")
print(folders)     # ye list main print kr dega, if mujhe sequence main chahiye toh loop ka use kr skte hai

# for folder in folders:
#     print(os.listdir(f"date/{folder}"))

print(os.getcwd())          # to know current working directory 
os.chdir("/User")    #to change directory
print(os.getcwd())


# os.remove()   removes a file
#   os.rmdir()  removes an empty directory
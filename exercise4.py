# Write a python program to translate a message into secret code language. Use the rule below
# to translate normal English into secret code language.

# Coding:
# If the word containes atleast 3 characters, remove the first letter and append it at the end.
# now append three random characters at the starting and the end 
# else:
# simply reverse the string

# Decoding:
# if the word contains less than 3 characters, reverse it
# else:
# remove 3 random charactes from start and end. Now remove the last letter and append it to
# the beginning.

# Your program should ask whther you want to code or decode.



# character = ''.join(random.choices(string.ascii_letters + string.digits , k=4))
    # print(character + new_word)   #string.digits add no.


# n="hello"
# print(n[::-1])


import random
import string
# word = input("Enter the word : ")
# n = len(word)
# if n >= 3:
#     new_word = word[1:]+word[0]
#     start = ''.join(random.choices(string.ascii_letters , k=3))
#     end = ''.join(random.choices(string.ascii_letters, k=3))
#     coded = start + new_word + end
#     print(coded)

    

#     decoded = coded[3:-3]
#     decoded = decoded[-1] + decoded[:-1]
   
#     print(decoded)

    
# else:
#     coded_word = word[::-1]
#     print("Coded word:", coded_word)

#     decoded_word = coded_word[::-1]
#     print("Decoded word:", decoded_word)




word = input("Enter the word : ")
choice = input("Enter your choice : encode or decode : ").lower()

if choice == "encode":
    if len(word) >= 3:
        new_word = word[1:]+word[0]
        start = ''.join(random.choices(string.ascii_letters, k=3))
        end = ''.join(random.choices(string.ascii_letters, k=3))
        encoded = start + new_word + end
        print(encoded)
    else:
        print(word[::-1])

elif choice == "decode":
    if len(word) >= 9:
        decode = word[3:-3]
        decode = decode[-1] +decode[:-1]
        print(f"decode word is {decode}")
    elif len(word) < 3:
        print(f"decoded word is : ", word[::-1])
    else:
        print("Invalid word!")
else:
    print("Invalid choice !!!")





















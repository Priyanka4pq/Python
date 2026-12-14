# Q: WHAT IS NAME MANGLING?
# A: Name Mangling: Name mangling is a mechanism in Python in which a variable or method starting with double underscores (__) is internally renamed by Python by adding _ClassName before its name.

# Example:
# - Original name: __name
# - Mangled name: _Student__name
# Remember: Name mangling private variables ko completely secure nahi banati. It only makes accidental access difficult.


# class Employee:
#     pass     # pass → Means do nothing. It allows us to create an empty class without an error.

# a = Employee()  # Creates an object of the Employee class.
# a.emp1 = 5   # We added a new variable (attribute) named emp1 to object a.
# # Remember: emp1 is an instance attribute of object a. It is not a class attribute.
# print(a.emp1)



# PUBLIC MODIFIERS

# class Employee:
#     def __init__(self):
#         self.name = "priyanka"

# obj = Employee()
# print(obj.name)

# class Employee:
#     def __init__(self, name):
#         self.name = name

# obj = Employee("priyanka")
# print(obj.name)



# PROTECTED MODIFIERS


# class Employee:
#     def __init__(self, name):
#         self._name = name

# obj = Employee("priyanka")
# print(obj._name)



# PRIVATE MODIFIERS


# class Employee:
#     def __init__(self, name):
#         self.__name = name

# obj = Employee("priyanka")
# # print(obj.__name)    gives error
# print(obj._Employee__name)
# print(obj.__dir__())
# print(obj.__class__)




class Student:
    def __init__(self):
        self._name = "Priyanka"
    
# Your _funName() method is a protected method because it starts with a single underscore.
    def _funName(self):
        return "helloPriyanka"

# Subject inherits the properties and methods of Student.
class Subject(Student):  
    pass

obj = Student()
obj1 = Subject()

print(obj._name)
print(obj._funName())

print(obj1._name)
print(obj1._funName())
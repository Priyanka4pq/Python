# The dir() function it tells us what methods and attributes an object has.
# It shows the attributes and methods available on the object


# name = "priyanka"
# print(dir(name))
# print(name.isalpha())
# print(name.isprintable())

# x =[1,2,3]    # [ ] -> list
# print(dir(x))
# print(x.__add__)

# y = (1,2,3)  # ( ) -> tuple
# print(dir(y))
# print(y.__ge__)



# DICT() -  The dict() function creates a dictionary in Python.
# A dictionary stores data in key-value pairs.

# class STudent:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#         self.cls = 1
    
#     def show(self):
#         print(f"{self.name} and {self.age}")

# p = STudent("priyanka",22)
# p.show()
# print(dir(p))
# print(p.__dict__)


# The help() function - it explains how something works and how to use it.
# print(help(STudent))





# super() is a built-in function in Python that allows a child class to access methods and constructors of its parent class.



# class ParentMethod:
#     def __init__(self, name, cls):
#         self.name = name
#         self.cls = cls
#     def Parent_method(self):
#         print(f"this is the parent class. {self.name} & {self.cls}")

# class Childclass(ParentMethod):
#     # def __init__(self,name,cls):    hm ye write bhi kr skte hai and nhi bhi.
#     #     super().__init__(name,cls)
#     def show(self):
#         print("this is child cls.")

# obj = Childclass("Priyanka","CSE")
# obj.show()
# obj.Parent_method()





# class ParentMethod:
#     def parent_method(self):
#         print("This is the parent method1.")

# class Childclass(ParentMethod):
#     def parent_method(self):
#         print("Harry")
#         super().parent_method()
#     def child_method(self):
#         print("This is the child method2.")
#         super().parent_method()

# child_obj = Childclass()
# child_obj.child_method()
# child_obj.parent_method()


class Employee:
    def __init__(self,name,id):
        self.name = name
        self.id = id

class Programmer(Employee):
    def __init__(self,name,id,lang):
        super().__init__(name,id)
        self.lang = lang

obj1 = Employee("abc",12)
obj2 = Programmer("asd",23,"Python")
print(obj1.name)
print(obj2.lang)

# we use classes to make custom data type.

# class Employee:
#     company = "Apple"
#     def show(self):
#         print(f"The name is {self.name} and company is {self.company}")

#     @classmethod
#     def changeCompany(cls, newCompany):
#         cls.company = newCompany

# e1 = Employee()
# e1.name = "Priyanka"
# e1.show()
# e1.changeCompany("Tesla")
# e1.show()
# print(Employee.company)



# CLASS METHODS AS ALTERNATIVES CONSTRUCTORS IN PYTHON

# class Employee:
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary
    
#     @classmethod
#     def fromStr(cls, string):
#         return cls(string.split("-")[0], string.split("-")[1])

# e1 = Employee("Priyanka" , 12000)
# print(e1.name)
# print(e1.salary)

# string = "John-1200"
# e2 = Employee.fromStr(string)
# print(e2.name)
# print(e2.salary)



# cls refers to the Employee class.
# @classmethod
# It makes fromStr() a class method.
# Here, cls refers to the Employee class.
# split("-")-> The split() method divides a string wherever it finds -.
# string.split("-")[0]  # John
# string.split("-")[1]  # 1200

# - Employee("Priyanka", 12000) → Normal constructor.
# - Employee.fromStr("Priyanka-12000") → Alternative constructor.





class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    @classmethod
    def fromString(cls, string):
        return cls(string.split("-")[0], string.split("-")[1])
    
s1 = Student("Priyanka", 22)
print(s1.name, s1.age)

data = "Priyanka-22"
s2 = Student.fromString(data)
print(s2.name, s2.age)
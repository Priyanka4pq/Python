# class Employee:
#     def __init__(self,name,id):
#         self.name = name
#         self.id = id
        
#     def showDetails(self):
#         print(f"the name of employee is : {self.name} and it's id is {self.id}")

# class programmer(Employee):
#         def show(self):
#             print("the default language is python")

# obj = Employee("priyanka",80)
# obj.showDetails()

# obj1 = programmer("rahul",80)
# obj1.showDetails()
# obj1.show()




# class Employee:
#     def __init__(self, name, id):
#         self.name = name
#         self.id = id

#     def show(self):
#         print(f"employee name is : {self.name} and id is : {self.id}")

# class detail(Employee):
#     def showDetails(self):
#         print(f"{self.name} details is 1,2,3,4")
    
# obj = Employee("abc",34)
# obj.show()
# obj1 = detail("sdf",45)
# obj1.showDetails()



class Employee:
    def __init__(self, name, id, salary):
        self.name = name
        self.id = id
        self.salary = salary

    def show(self):
        print(f"employee name is {self.name}\nit's id is {self.id}\nand it's salary is {self.salary}")

obj = Employee("abc",23,30000)
obj.show()
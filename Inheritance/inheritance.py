class Employee:
    def __init__(self,name,id):
        self.name = name
        self.id = id
        
    def showDetails(self):
        print(f"the name of employee is : {self.name} and it's id is {self.id}")

class programmer(Employee):
        def show(self):
            print("the default language is python")

obj = Employee("priyanka",80)
obj.showDetails()

obj1 = programmer("rahul",80)
obj1.showDetails()
obj1.show()
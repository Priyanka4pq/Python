# A class is a blueprint used to create objects.
# info() -> This is a method()
# self refers to the current object.
# When a.info() is called, self refers to a.
# When b.info() is called, self refers to b.

class Person:
    name = ""
    occupation = ""
    networth = 10

    def info(self):
        print(f"{self.name} is a {self.occupation}")


a = Person()
a.name = "rahul"
a.occupation = "CFA"
# print(a.name,"is a",a.occupation)

b = Person()
b.name = "radha"
b.occupation = "FD"


c= Person()
c.name = "Priyanka"
c.occupation = "SD"


a.info()
b.info()
c.info()
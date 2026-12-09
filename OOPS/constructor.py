# constructor is a special method in a cls used to create and initialize an object of a cls.it get's called automatically when an object of a class is created.


# types of constructor -> Parameterized constructor & Default constructor


#  when a constructor accepts arguments along with self, it is known as parametrized constructor.

# when a constructor doesn't accepts argument except self, it is known as default constructor.

class Person:

    def __init__(self, name, occ):    # ye __init__ ek dender method hai and isme self provide krte hai.
        print("Hey I am a person")
        self.name = name
        self.occ = occ
    
    def info(self):
        print(f"{self.name} is a {self.occ}")
    
a = Person("Priyanka","developer")
b = Person("Rahul","CFA")
a.info()
b.info()

#  def __init__(self, name, occ):  name, occ is argument
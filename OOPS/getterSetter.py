# 1. Getter: Reads an attribute's value.
# 2. Setter: Changes an attribute's value.
# 3. @property: Allows you to use getter and setter methods like normal attributes.

# __init__() is the constructor.
# value receives the value when an object is created.
# self._value stores that value inside the object.
# _value indicates that the attribute is intended for internal use.


# Important: The getter does not change _value. It only returns a calculated value.


# getter are used to access the values of an object's properties.
class MyClass:
    def __init__(self, value):   #constructor
        self._value = value

    def show(self):
        # This method simply prints the actual value stored in _value.
        print(f"Value is {self._value}")

    @property    # getter
    def ten_value(self):
        return 10*self._value

    @ten_value.setter   #setter
    def ten_value(self,new_value):   #same method as getter
        self._value = new_value


obj = MyClass(10)
obj.ten_value = 67
print(obj.ten_value)
obj.show()
# print(obj.value)



# What happens internally?
# 1. Python detects that you are assigning a value to ten_value.
# 2. It calls the setter method.
# 3. new_value receives 67.
# 4. self._value = new_value executes.
# 5. Now _value becomes 67.
# Notice: The setter directly updates _value, not ten times the value.

step - 1
obj = MyClass(10)
initially -> _value = 10

step - 2
obj.ten_value = 67
setter executes:
self._value = 67 
now: _value = 67

step - 3
print(obj.ten_value)

getter executes:
return 10* self._value
o/p - 670

step - 4
obj.show()
The show method prints the actual _value.  value is 67



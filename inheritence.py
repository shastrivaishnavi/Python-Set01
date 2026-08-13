# Create a parent class Employee and child class Person. Convert the student's name to uppercase.

class Employee:
    def __init__(self, name):
        self.name = name

    def get_name(self):
        return self.name.upper()


class Person(Employee):
    pass

obj = Person("vaishnavi")
print(obj.get_name())


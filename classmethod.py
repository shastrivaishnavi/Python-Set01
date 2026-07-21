class Dog():
    def __init__(self,name,age):
        # initialization of contructor
        self.name = name
        self.age = age

    def Bark(self,time):
        self.time = time
        print("Hello humans")
        print(self.time)

dog1 = Dog("xyz",5)
print(f"Name of dog1 is {dog1.name} {dog1.age}")
dog1.Bark(10)
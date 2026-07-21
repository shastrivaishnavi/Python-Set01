class Calculator():
    def __init__(self,a,b):
        self.a = a
        self.b = b

    def add(self,a,b):
        result = a + b
        print(result)

    def sub(self,a,b):
        if a > b:
                result = a - b
                print(result)
        else:
                result = b - a
                print(result)

    def multi(self,a,b):           
        result = a * b
        print(result)

    def div(self,a,b):
         if b >= 1:
               result = a / b
               print(result)
         else:
               exit
    
addition = Calculator(2,5)
addition.add(2,5)
substraction = Calculator(4,5)
substraction.sub(4,5)
multiplication = Calculator(6,7)
multiplication.multi(6,7)
division= Calculator(15,5)
division.div(15,5)


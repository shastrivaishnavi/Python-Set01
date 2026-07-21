user_choice = int(input("Enter a number"))
def add():
        a = int(input("add first number"))
        b = int(input("add second number"))
        result = a + b
        return result
def sub():
        a = int(input("add first number"))
        b = int(input("add second number"))
        if a > b:
                result = a - b
        else:
                result = b - a
        return result
def multi():
        a = int(input("add first number"))
        b = int(input("add second number"))
        result = a * b
        return result
def div():
        a = int(input("add first number"))
        b = int(input("add second number"))
        if b >= 1:
               result = a / b
               return result
        else:
               exit
    

if user_choice == 1:
     w = add()
     print(w)
elif user_choice == 2:
     x = sub()
     print(x)
elif user_choice == 3:
     y = multi()
     print(y)
elif user_choice == 4:
     z = div()
     print(z)
else:
     print("Invalid choice")

        

          
     

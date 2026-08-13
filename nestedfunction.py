
def function1(x):
    def function2(y):
        return x * y
    return function2

double = function1(2)
triple = function1(3)

print(double(10))
print(triple(10))
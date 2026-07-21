
# def addition(a,b):
#     result = a + b
#     print(result)

add = lambda a,b: a+b
print(add(3,5))

sub = lambda a,b: a-b
print(sub(6,3))

square = lambda a: a**2
print(square(5))

sub2 = lambda a,b: a-b if a > b else b - a
print(sub2(3,9))
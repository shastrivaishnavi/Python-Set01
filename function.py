a = int(input("enter a"))
b = int(input("enter b"))

def sum(a,b):
        result = a + b
#        print(result)
        return result


def sub(a,b):
        if a > b:
                result = a - b
        else:
                result = b - a
 #       print(result)
        return result

d = sum(a,b)
g = sub(a,b)

print(d,g)
print("result of sum is", d , "and result of sub is", g)




def outer():
    x = 10

    def inner():
        x = 20
        print("Inner:", x)

    inner()
    print("Outer:", x)

outer()


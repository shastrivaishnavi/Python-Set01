def outer():
    print("Outer Start")

    def inner():
        print("Inner Function")

    inner()
    print("Outer End")

outer()
"""
step 1 line 10
step 2 line 1
step 3 line 2 >> print stmnt
step 4 line 4 >> create inner
step 5 line 7 >> print  /call
step 6 line 8 >> print outer

"""
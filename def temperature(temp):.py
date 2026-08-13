def temperature(temp):
    def c2f(x):
        return 9*x/5+32
    result = "It's" + str(c2f(temp))+"Degrees!"
    return result
print(temperature(20))
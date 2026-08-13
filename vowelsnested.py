def function1(string):
    def function2():
        vowels = "aeiouAEIOU"
        count = 0
        for ch in string:
            if ch in vowels:
                count +=1
        return count
    return function2() 

print(function1("vaishnavi"))


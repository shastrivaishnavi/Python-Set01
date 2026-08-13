vowels = "aeiou"
with open("file", "r") as file:
    count = 0 
    data = file.read().upper()
    for char in data:
        if char in vowels:
            count +=1
print(count)


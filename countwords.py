
with open("file", "r") as file:
    for line in file:
        name = line.strip()
        count = 0
        for char in name:
            count +=1 
        print(name, count)


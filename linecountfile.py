with open("file", "r") as file:
    linecount = 0
    for line in file:
        name = line.strip()
        linecount +=1
        print(linecount, name)

file = open("file", "r")
content = file.readline()
print(content)
file.close()

#OR

with open("file", "r") as file:
    content = file.read()
    print(content)
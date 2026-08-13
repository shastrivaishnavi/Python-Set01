text = "aabbcdeff"
dict = {}
list = []
for i in text:
    if i in dict:
        dict[i] +=1
    else:
        dict[i] = 1

for key,value in dict.items():
    if value == 1:
        list.append(key)

print(list[0])
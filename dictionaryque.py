

# for word in words:
#     if word not in dictionary:
#         dictionary[word] = 0
        
#     dictionary[word] += 1
# print(dictionary)

from collections import defaultdict
words = ["banana", "orange", "apple", "orange", "banana"]
newdict = defaultdict(int)
for word in words:
    newdict[word] +=1

print(dict(newdict))




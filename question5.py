# Create a dictionary where the key is the word length and the value is the list of words



# I/p - words = ["cat", "dog", "elephant", "bat", "apple"]
# O/P - {
# 3: ['cat', 'dog', 'bat'],
# 8: ['elephant'],
# 5: ['apple']
# }

words = ["cat", "dog", "elephant", "bat", "apple"]
result = {}

for word in words:
    length = len(word)
    if length in result:
                result[length].append(word)
    else:
        result[length] = [word]

print(result)

    
    

#  Swap dictionary keys and values.

# student = {
#     "Alice": 90,
#     "Bob": 80,
#     "John": 70
# }

# O/P 

# {
# 90:'Alice',
# 80:'Bob',
# 70:'John'
# }

student = {
    "Alice": 90,
    "Bob": 80,
    "John": 70
}

reverse = {}

for key,value in student.items():
        reverse[value] = key

print(reverse)
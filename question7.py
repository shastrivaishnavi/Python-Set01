# Sort a dictionary based on values.

# I/P - student = {
#     "John": 75,
#     "Alice": 90,
#     "Bob": 82
# }

# O/P - {
# 'John':75,
# 'Bob':82,
# 'Alice':90
# }

####### PENDING #######


student = { "John": 75, "Alice": 90, "Bob": 82 }
sorted = []

for key,value in student.items():
    sorted.append(value)

result = sorted.sort()
print(result)

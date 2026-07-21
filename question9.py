
#  Rotate a list to the right by k positions.

# Input:
# [1,2,3,4,5]
# k=2

# Output:
# [4,5,1,2,3]
 


numbers = [1, 2, 3, 4, 5]
k = 2
result = numbers[-k:] + numbers[:-k]

print(result)



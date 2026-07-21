numbers = [1, 2, 3, 2, 4, 1, 5]

# Below is first method 

# output = []

# for num in numbers:
#     if num not in output:
#         output.append(num)

# print(output)

numbers.sort()  
i = 0
while i < len(numbers) - 1:
    if numbers[i] == numbers[i+1]:
        numbers.pop(i+1)  
    else:
        i += 1  # Only move forward if they are not equal

print(numbers) 
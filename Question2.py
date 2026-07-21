numbers = [1, 2, 2, 3, 3, 3, 4]
count = {}

for num in numbers:
    if num in count:
        count[num] += 1
    else:
        count[num] = 1

print(count)  # Output: {1: 1, 2: 2, 3: 3, 4: 1}



#METOD 2 
# numbers = [1, 2, 2, 3, 3, 3, 4]

# # Step 1: Initialize an empty list and extract unique numbers as in question1

# unique_numbers = []
# for num in numbers:
#     if num not in unique_numbers:
#         unique_numbers.append(num)

# # Step 2: Initialize an empty dictionary and count frequencies
# counts_dict = {}
# for unique_num in unique_numbers:
#     # Use the built-in .count() method on the original list
#     counts_dict[unique_num] = numbers.count(unique_num)

# print(counts_dict)  # Output: {1: 1, 2: 2, 3: 3, 4: 1}

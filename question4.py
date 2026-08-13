# /* Find the second largest unique number in a list.

# Hint - You Can use sort()

# I/P - numbers = [10, 50, 30, 50, 20]
# O/P - Second Largest: 30
# */

numbers = [10, 50, 30, 50, 20]
nonduplicate = []

for i in numbers:
    if i not in nonduplicate:
        nonduplicate.append(i)

nonduplicate.sort()
second_largest = nonduplicate[-2]

print(second_largest)



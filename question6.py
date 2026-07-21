
#  Find missing numbers from 1 to 10 using sets.

# I/P - numbers = [1, 2, 4, 6, 7, 10]

# O/P -  {3,5,8,9}

numbers = [1, 2, 4, 6, 7, 10]
set =  {1,2,3,4,5,6,7,8,9,10}


for i in numbers:
    if i in set:
        set.remove(i)

print(set) 
list1 = [1,2,4,5]
# list2 = []

# def square(list1):

#     for i in range(len(list1)):
#         list2.append(list1[i] ** 2)
#     print(list2)

# square(list1)

result = map(lambda x: x**2, list1)
print(list(result))
d1 = {'a': 10, 'b': 20}
d2 = {'b': 30, 'c': 40}
# result = d1.copy()


# for key, value in d2.items():
#     if key in result:
#         result[key] = result[key] + value
#     else:
#         result[key] = value

# print(result)

result = {k: d1.get(k, 0) + d2.get(k, 0) for k in d1.keys() | d2.keys()}
print(result)
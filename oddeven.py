# def odd_even():
#     a = int(input("enter a number"))
#     if a % 2 == 0:
#         print("even")
#     else:
#         print("odd")

odd_even = lambda a:"Even" if a%2 == 0 else "Odd"
print(odd_even(5))

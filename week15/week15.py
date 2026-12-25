# def divide(a, b):
#         try:
#             print("program is starting")
#             result = a / b
#             print("The result is", result)
#         except ZeroDivisionError:
#               print("You can not make zero devision")
#         print("Program is finished")


# divide(10, 4)
# divide(5, 0)

# def readspoint():
#       while True:
#             text = input("Enter a positive integer :")
#             try:
#                 n = int(text)
#                 if n > 0:
#                       return n
#                 else:
#                     print(n, "is not positive integer"),
#             except ValueError:
#                   print(text, "is not an integer, try again")

# number = readspoint()

# print("The number you entered:", number)

# def calculate(text):
#     parts = text.split()
#     if len(parts) != 3:
#         return "Hatalı ifade"
#     op = parts[1]
#     try:
#         a = float(parts[0])
#         b = float(parts[2])
#         if op == "+":
#             result = a + b
#         elif op == "-":
#             result = a - b
#         elif op == "*":
#             result = a * b
#         elif op == "/":
#                 result = a / b
#         else:
#             return "Bilinmeyen işlem"
#     except ValueError:
#        return "Not a Number"
#     except ZeroDivisionError:
#         return "You can not divide by zero"
#     return result

# while True:
#     text = input("Operation (to quit press q): ")
#     if text == "q":
#         break
#     print(calculate(text)) 

# def process(data, index):
#     try:
#         value = data[index]
#         result = 100 / value
#     except IndexError:
#         print("Index out of range")
#     except ZeroDivisionError:
#         print("You can't divide by zero")
#     else:
#         print("Result: ", result)
#     finally:
#         print("The process is over")

# nums = [4, 0, 5]
# process(nums, 0)
# process(nums, 1)
# process(nums, 7)

prices = {"elma": 10, "muz": 15, "armut": 20}
cart = {"elma": "3", "muz": "iki", "kiraz": "2", "armut": 1}

def totalCost(prices, cart):
    total = 0
    for item in cart:
        try:
            quantity = int(cart[item])
            total = total + prices[item] * quantity
        except ValueError:
            print("Invalid cart item")
        except KeyError:
            print("Key not found")
    return total

print("Total cost is", totalCost(prices, cart))
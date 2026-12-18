# #question1
#
# str = input("Please give me a string:")
# alphabet = "qwertyuıopğüasdfghjklşizxcvbnmöç"
# dichr = {}
# for i in str.lower():
#     if i in alphabet:
#         if i in dichr:
#             dichr[i] = dichr[i] + 1
#         else:
#             dichr[i] = 1
#
# sorts=dict(sorted(dichr.items()))
#
# for k in sorts:
#     print(k, sorts[k])
from gettext import translation

#
# #question2
#
# def add_fruit(inventory, fruit, quantity=0):
#     if fruit in inventory:
#         inventory[fruit] += quantity
#     else:
#         inventory[fruit] = quantity
#
# new_inventory= {}
#
# add_fruit(new_inventory, 'strawberries', 10)
# print('strawberries' in new_inventory)
# print(new_inventory['strawberries'])
# add_fruit(new_inventory, 'strawberries', 25)
# print(new_inventory['strawberries'])
# add_fruit(new_inventory, 'bananas')
# print(new_inventory['bananas'])


# #question3
#
# translation_pirate = {"sir":"matey","hotel":"fleabag inn","student":"swabbie","boy":"matey","madam":"proud beauty","professor":"foul blaggart","hello":"avast","students":"swabbies"}
#
# sentence = input("Please enter a sentence: ")
# def translator(sentence,translation):
#     new_sentence = []
#     low = sentence.lower()
#     splitsentence = low.split()
#     for word in splitsentence:
#         if word in translation:
#             word=translation[word]
#             new_sentence.append(word)
#         else:
#             new_sentence.append(word)
#     string = " ".join(new_sentence)
#     return string
#
# print(translator(sentence,translation_pirate))

# #question4
# #a)
# grades = {"Ayşe": [85, 92, 78], "Mehmet": [55, 61, 48], "Zeynep": [90, 88, 95], "Can": [70, 65, 80]}
# def avarage(scores):
#     total = 0
#     for name in scores:
#         total += name
#     return total / len(scores)
#
# #b)
# def getGrade(mark):
#
#     if mark >= 90:
#         return "A"
#     elif mark >= 80:
#         return "B"
#     elif mark >= 70:
#         return "C"
#     elif mark >= 60:
#         return "D"
#     else:
#         return "F"
#
# def reportGrades(grades):
#     for name in grades:
#         avg = avarage(grades[name])
#         print(name, round(avg,1), getGrade(avg))
#
# def topStudent(scores):
#     best = None
#     for name in scores:
#         if best is None or avarage(scores[name]) > avarage(scores[best]):
#             best = name
#     return best
# reportGrades(grades)
# print("The best is",topStudent(grades))

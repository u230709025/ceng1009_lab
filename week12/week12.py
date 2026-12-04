## exercise1

# list1 = [1,2,3,4]
# list2 = ["Red","Green","Black"]
#
# def combine_list(l1,l2):
#     combined = l1 + l2
#     print (combined)
#
# combine_list(list1,list2)


# #exercise2
# list_a = [1, 2, 3, 4, 5]
# list_b = [3, 4, 5, 6, 7]
#
# def ishere(l1,l2):
#     for i in l1:
#         if i in l2:
#             print(i)
#
# ishere(list_a,list_b)

# #exercise3
#
# a = input("Please give me a list:")
# lista=[]
# for i in a:
#     lista.append(i)
#
# def checkpalindrome(l):
#     checklist = []
#     for i in l:
#         checklist=[i] + checklist
#     if checklist == l:
#         print("Palindrome")
#         print(checklist)
#     else:
#         print("Not Palindrome")
#         print(checklist)
#
#
# checkpalindrome(lista)
#
# #exrcise4
#
# def second_largest(lst):
#     lst.remove(max(lst))
#     b=max(lst)
#     return b
#
# print(second_largest([1,2,3,4,5]))


# #exrcise5
#
# def filter_range(lst):
#     newlist=[]
#     for i in lst:
#         if i>=10 and i<=50:
#             newlist.append(i)
#     newlist.sort()
#     return newlist
# print(filter_range([1,5,9,11,10,21,30,51,50,49]))


#exam questions
# # question1
# def interleavestrings(s1,s2):
#     result = ""
#     for x in range(len(s1)):
#         result += s1[x] + s2[x]
#     return result
#
# print(interleavestrings("abcd","1234"))

# # question2
#
# def factorial(n):
#     factorial = 1
#     for i in range(1,n+1):
#         factorial = factorial*i
#     return factorial
#
# def isStrong(n):
#     total = 0
#     for digit in str(n):
#         total = total + factorial(int(digit))
#     return total == n
# print(isStrong(10))
# print(isStrong(145))

# question3


# passed = 0
# failed = 0
# total = 0
# count = 0
#
# score = int(input("Enter Score: "))
#
# while score != -1:
#     if score >= 60:
#         passed = passed + 1
#     else:
#         failed = failed + 1
#
#     total = total + score
#     count = count + 1
#     score = int(input("Enter Score: "))
#
# print("Passed: ", passed)
# print("Failed: ", failed)
#
# if count == 0:
#     print("No scores entered")
# else:
#     print("Average :" , total/count)



#question4

# def modify(x, numbers):
#     x += 5
#     numbers[0] = x
#     numbers.append(x * 2)
#     return x
# a = 3
# list1 = [1, 2, 3]
# list2 = list1
# list3 = list1[:]
#
# b = modify(a, list1)
# list2[1] = a + b
# list3.append(b)
#
# print(a, b)
# print(list1)
# print(list2)
# print(list3)

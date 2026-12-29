#Data structure

# list 
# syntex of list 

# l = [12,13,14,15,16]

# print(l)

#superpowers of list 🕸️💪
 
# Heterogenous nature
# a list can store anykind of data type at the same time 
# example 
# a = [12,13,14,"hello",[123],True,(123),print()]

# print(a)

#ordered 

# a = [10,20,30,40,50]
# print(a[0])
# j = (a[0:3]) 

#mutable 
# you can change any value of list 

# a = [10,20,3,40,50]
# a[2] = 30 
# print(a)


#Duplicates 
#List can store duplicate items 

# a = [12,12,12,12,12,12,12]

#list traversing 

# a = [10,20,30,40,50]

#method 1 -> traversing over elements 
# for i in a:
#     print(i)

#method 2 -> iterating over index 

# for i in range(5):
#     print(f"a{i} -> {a[i]}")


# a = [10,20,30,40]

# print(a.index(10))

#print list element in reverse order 

# a  = [10,23,67,12,45,23,90]
# b = []
# for i in range (len(a)-1,-1,-1):
#     b.append(a[i])

# print(b)

# approch for an palindromic list  

# a = [20,10,30,40,30,20,10]
# b = []

# for i in range(len(a)-1,-1,-1):
#     b.append(a[i])

# if a == b:
#     print("palimdromic list")
# else:
#     print("not a palimdrome")

# a = [10,20,30,30,20,10]

# v = len(a)-1
# for i in range(0,len(a)//2):
#     if a[i] == (a[v]):
#         v = v -1 
#     else:
#         print("not a palindrome")
#         break
# else:
#     print("palindrome")


# a = [10,20,30,30,20,10]

# v = len(a)-1
# for i in range(0,len(a)//2):
#     if a[i] == (a[v]):
#         v = v-1
#     else:
#         print("not an palindrome")
#         break
# else:
#     print("palindrome")

# a = [10,20,30,30,20,10]

# v = len(a)-1
# for i in range(0,len(a)//2):
#     if a[i] == (a[v]):
#         v = v-1
#     else:
#         print("not an palindrome")
#         break
# else:
#     print("nota an palindrome")

# a = [10,20,30,30,20,10]

# v =len(a)-1
# for i in range(0,len(a)//2):
#     if a[i] == (a[v]):
#         v = v-1
#     else:
#         print("not an palimdrome")
#         break
# else:
#     print("palindrome")


# a = [10,20,30,30,20,10]
# v = len(a)-1
# for i in range (0,len(a)//2):
#     if a[i] == (a[v]):
#         v = v-1
#     else:
#         print("not an palindrome")
#         break
# else:
#     print("palindrom")

# a = [10,20,30,30,20,10]

# v = len(a)-1
# for i in range(0,len(a)//2):
#     if a[i]==(a[v]):
#         v =v-1
#     else:
#         print("not an palindrome")
#         break
# else:
#     print("palindrome")

# a = [10,20,30,30,20,10]

# v = len(a)-1
# for i in range(0,len(a)//2):
#     if a[i] == (a[v]):
#         v = v-1
#     else:
#         print("not an palindrome")
#         break 
# else:
#     print("palimdrome")


# a = [10,20,30,30,20,10]
# v = len(a)-1
# for i in range(0,len(a)//2):
#     if a[i] == (a[v]):
#         v = v-1
#     else:
#         print("not an palindrome")
#         break
# else:
#     print("palindrome")

# a = [10,20,30,30,20,10]
# v = len(a)-1
# for i in range(a,len(a)//2):
#     if a[i] == (a[v]):
#         v = v-1
#     else:
#         print("not an palindrome")
#         break
# else:
#     print("palindrome")


# a = [10,20,30,30,20,10]
# v =len(a)-1
# for i  in range(0,len(a)//2):
#     if a[i] == (a[v]):
#         v = v-1
#     else:
#         print("not an palindrome")
#         break
# else:
#     ("palindrome")

# a = [10,20,30,30,20,10]
# v =len(a)-1
# for i in range(0,len(a)//2):
#     if a[i] == (a[v]):
#         v = v-1
#     else:
#         print("not an palindrome")
#         break
# else:
#     print("palindrome")

    
# a = [10,20,30,30,20,10]
# v =len(a)-1
# for i in range(0,len(a)//2):
#     if a[i] ==(a[v]):
#         v = v-1
#     else:
#         print("not an palindrrome")
#         break
# else:
#     print("palindrome")

# a = [1,2,3,4,5,9,8,7,6]

# v = len(a)-1
# for i in range(0,len(a)//2):
#     if a[i] == (a[v]):
#         v = v-1
#     else:
#         print("not an palindrome")
#         break
# else:
#     print("palindrome")


# a = [9,8,7,6,5,4,5,6,7,8,9]
# v =len(a)-1
# for i in range(0,len(a)//2):
#     if a[i]==(a[v]):
#         v = v-1    ################################
#     else:
#         print("not an palindrome")
#     break
# else:
#     print("palindrome")
#24/12/26
#pranav bhaiya class 
#calculate the average of all elements in a list 
#Example 
#input = [10,20,30,40]
#output mean = 25.0

# list = [1,2,3,4,5]
# n = len(list)
# sum = 0 

# for element in list:
#     sum+=elem
# print("mean is {sum/n}")

#write a python program to remove duplicate elements fron the list while keeping

#input:[1,2,2,3,1,4]
#output:[1,2,3,4]
# condition Don't use set().

# num = [1,3,4,5,3,4,5]
# res = []
# for n in num:
#     if n not in res:
#         res.append(n)
# print(res)

# find the larest number in this list ##### question solving 
#28/12
# l = [10,20,30,40,50,60]

# index = 0
# max = l[0]
# for i in range(1,len(l)):
#  if l[i] > max:
#   index = i 
#   max = l[i]

# print(f"your largest number is {max} at {index}")
# a = [23,12,84,10,20]
# for j in range(lenn(a)-1):
#  for i in range(len(a)-1):
#     if a[i] > a[i+1]:
#         a[i],a[i+1] = a[i+1],a[i]
        
#         for i in range(len(a)-1):
#             if a[i] > a[i+1]:
#                 a[i],a[i+1] = a[i+1],a[i]
# print(a)

# #
# a = [12,67,13,82,34,67,12]
# for j in range(len(a)-1-j):
#      for i in range(len(a)-1):
#       if a[i] > a[i+1]:
#          a[i],a[i+1] = a[i+1],a[i]\
#print(a)


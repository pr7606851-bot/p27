# functions 
# a =152
# b = 556
# c = 865
# d = 165
# copy = a 
# rev = 0
# while a>0:
#  rev = rev + 10 + a % 10 
# a = a // 10 

# if copy == rev:
#   print("pallindrome number")
# else:
#   print("not a pallindrome number") 
# the problem is we cannot use this code for multiple  variables 
#it can be only used for (a)

#user defined function 
# def hello ():
#   print("hello how are you doing")

#   hello 


# def palindrome (a): #a is the parameter 
# copy = a 
# rev = 0 
# while a > 0:
#   rev = rev * 10 + a%10
#   a = a // 10 

# if copy == rev:
#   print("palindrome number ")
# else :
#   print(" not a palindrome")


# def brother(name):
#     print(f"Your name is {name}")

# brother("harsh")

#paramaters and arguments 
#you can have multiple arguments and parameters 

# def addition(a,b,c):
#     print(f"your number is {a+b+c}")

# addition(12,12,12)

#types of arguments/parameters 

#1) positional arguments 

# def info(name,age,number,email):
#     print(f"your name is {name}")
#     print(f"your age is {age}")
#     print(f"your number is {number}")
#     print(f"your email is {email}")

# #sitution 1 -> your have to provide age before name 
# #you have defult/keyword arguments 

# info(age=23,name ="Udit",number=123456789,email="sjthrwgt")
# info("udit",23,email = "asdfgh",number=23456787654)
# you cannot use any positional arguments after keyword 
#arguments 


#sitution -> you dosen't have the number of one student 

#here you can use defalt parameters
# def info(name,age,email ,number=None):
#     print(f"your name is {name}")
#     print(f"your age is {age}")
#     print(f"your number is {number}")
#     print(f"your email is {email}")

# info("udit",23,"udit@gmail.com",456789)
#rule 1 after defult parameters you cannot write parameters 

#stack memory 

# def hello1():
#     hello2()
#     print("hello1")

# def hello2():
#     hello3()
#     print("hello2")

# def hello3():
#     hello4()
#     print("hello3")

# def hello4():
#     hello1()
#     print("hello4")

# hello1()

#return keyword 

# def hello():
#     print("How are you")
#     return"What is your name"


# a = hello()
# print(a)

#print numbers from 1 to 500

#you cannot use for loops 
#you cannot use while loops 
#you cannot write print 500 times 

# def number(n):
#     if n == 501:
#         return None
#     print(n)
#     number(n+1)

# number(1)

# #print 500 to 1 
# #reverse the prewvious question 


# def number(n):
#     if n == 501:
#         return None 
#     number(n+1)
#     print(n)

# number(1)





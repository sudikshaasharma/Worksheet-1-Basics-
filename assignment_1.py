# Q1
print("Twinkle, twinkle, little star,\n\tHow I wonder what you are! \n\t\tUp above the world so high,\n\t\tLike a diamond in the sky.\nTwinkle, twinkle, little star,\n\tHow I wonder what you are")

# Q2
first = input("Enter first name: ")
last = input("Enter last name: ")
print(last, first)

# Q3
import math
r = float(input("Enter radius: "))
area = math.pi * r**2
print("Area =", area)

# Q4
color_list = ["Red","Green","White","Black"]
print(color_list[0], color_list[-1])

# Q5
n = int(input("Enter n: "))
print(n + n*n + n*n*n)

# QUE6

# a=(input("enter number"))
# b=a.split(",")
# c=tuple(b)
# print("list: ",b)
# print("tuple: ",c)

# QUE7
# c=int(input("enter temperature in celsius"))
# f=(c*9/5)+32
# print("the temperature in f is" ,f)

# Que8
# a=int(input("enter number1: "))
# b=int(input("enter number2: "))
# a=b
# b=a
# print("number1 is: ",a)
# print("number2 is: ",b)
# for i in range(6):
#     a=a+1
#     print("the incrementation is: " ,a)

# QUE9
# a=int(input("enter a number: "))
# if(a/2==0):
#     print("the number is even",a)
# else:
#     print("the number is odd",a)

#QUE10
# a=int(input(("enter the year: ")))
# if(a/4==0 ):
#     print("the year is leap")
# else:
#     print("this is not a leap year")

#QUE11
# import math
# x1=int(input("enter first x cordinate: "))
# x2=int(input("enter second x cordinate: "))
# y1=int(input("enter first y cordinate: "))
# y2=int(input("enter second x cordinate: "))
# distance=math.sqrt((x2-x1)**2+(y2-y1)**2)
# print("distance is: " ,distance)

#QUE12
# a=int(input("enter angle_1: "))
# b=int(input("enter angle_2: "))
# c=int(input("enter angle_3: "))
# if(a+b+c==180):
#     print("anles will form a triangle")
# else:
#     print("anles will not form a triangle")

#QUE 13
# p=int(input("principal: "))
# t=int(input("time: "))
# r=int(input("interest: "))
# n=int(input("no. of times interest: "))
# a=p(1+r/n)**(r*t)
# print("amount is",a)
# ci=a-p
# print("compound interest  is: ", ci)

# QUE14
# a=int(input("enter number: "))
# if(a<2):
#         print(" not prime")
# else:
#  for i in range(2,int(a**0.5)+1):
#         if(a%i==0):
#          print(" not prime")
#         break
#  else:
#         print(" prime")


#QUE15
# N=int(input("enter the number: "))
# total=0
# for i in range(1,N+1):
#     total =+i **2
#     print(total)

# a = int(input("Enter number: "))
# if a < 2:
#     print("Not prime")
# else:
#     for i in range(2, int(a ** 0.5) + 1):
#         if a % i == 0:
#             print("Not prime")
#             break
#     else:
#         print("Prime")

#functions
# def func():+++
#     print("hello")
# func()

# def func(name):
#     print("hello" +name)
# func("rohit")
# def func(a,b):
#     return(a+b)
# print(func(3,4))
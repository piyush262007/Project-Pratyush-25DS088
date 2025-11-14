
# my_list=["apple","banana",1,3,5,7]
# my_list.insert(2,"svchm")
# print(my_list)



# list1=[1,2,3]
# list2=[4,5,6]

# list1.extend(list2)
# print(list1)

# #remove

# list1=[1,2,3,"apple",4,5,6]

# list1.remove("apple")
# print(list1)



# #New code 

# list1=[1,2,3,4,5,6]
# list1.append("apple")
# print(list1)

# list1.insert(2,"banana")
# print(list1)

# list1.remove("apple")
# print(list1)

# list1.pop()
# print(list1)

# list1.clear()
# print(list1)


# list1=[]

# list1.insert(1,2)
# print(list1)

# list1[0]="hello"
# print(list1)


# #looplists


# list1=[1,2,3,4,5,6]
# for x in list1:
#     print(x)

#     list1=[1,2,3,4,4,4,5,6]
#     for x in list1:
#         print(x)


# #sort

# list1=[2,5,2,7,4,3]
# list1.sort()
# print(list1)


# list=[1,2,3,4,5,6,7,8]
# list.sort(reverse=True)
# print(list)

# text1="jai"
# print(text1.upper())

# print(text1.lower())
# print(text1.strip())
# print(text1.replace("hello","world"))
# print(text1.split())


# print(x)

# x=5
# y=10

# print(x==y)
# print(x!=y)
# print(x>=y)
# print(x<=y)
# print(x>y)
# print(x>y)

# x=8
# y=x
# z=10
# print(x is y)
# print(x is not y)

# students={
#     "name":"chander",
#     "age" : 30,
#     "grades":"A"
# }
# print(students)

# #if else
# age=20

# if age>=18:
#     print("you are adult")
# else:
#     print("you are not adult")



# age=18
# if age>=18:
#       print("you are adult")
# elif age==18:
#      print("you are teen")
# else:
#      print("you are not adult")




# x=15

# if x>10:
#      print("x is greater than 10")

#      if x>20:
#           print("x is greater than 20")
# else:
#           print("x is not greater than 20")



# x=55
# if x%2==0:
#      print("this number is even")     
# else:
#      print(" this number is odd") 


# x=18
# if x>=18:
#   print("you are eligible for driving")

# else:
#   print("you are not eligible")


# fruits=["apple","banana","cherry"]
# for fruits in fruits:
#      print(fruits)


# word="python"
# for letter in word:
#     print(letter)



# for i in range(5):
#     print(i)



# for i in range(1,10,2):
#     print(i)


# for i in range(1,4):
#     print(i)



# for i in range(1,4):
#  for j in range(1,3):
#   print(f"i={i},j={j}")



# for i in range(1,6):
#     if i==4:
#         break
#     print(i)


# for i in range(1,21):
#     print(i)


# for i in range(1,31):
#     if i%2==0:
#       print(i)


# colour=["red","blue","green"]  
# for colour in colour:
#     print(colour)


# def greet():
#     print("hello,python!")
# greet()


# def greet(name):
#     print(f"hello,{name}!")
# greet("jai")

# greet("pratyush")

# greet("pawan")




# def add(a,b):
#     return a+b

# result=add(60,9)
# print(result)




# def sub(a,b):
#     return a-b

# result=sub(70,1)
# print(result)



# def multi(a,b):
#     return a*b

# result=multi(9,2)
# print(result)



# def greet(name="student"):
#     print(f"hello,{name}!")
# greet()
# greet("pratyush")



# def greet(name="hello"):
#   print(f"hello")
# greet()



# def add(a,b):
#     return a+b

# result=add(22,2)
# print(result)



# x=55

# def my_func():
#     y=65
#     print("inside",x,y)

# my_func()
# print("outside",x)
# print()



# class Car:
#     def __init__(self,brand,color): 
#       self.brand=brand
#       self.color=color

#     def drive(self):
#       print(f"{self.color} {self.brand} is driving")


# car1=Car("bmw","black") 
# car2=Car("verna","white")

# car1.drive()
# car2.drive()


# import array
# numbers=array.array("i",[1,2,3,4,5])
# print(numbers)



# import array
# numbers=array.array[1,2,3,4,5]
# print(numbers)



# from numpy import random

# x=random.randint(100)

# print(x)

# x=random.rand()

# print(x)


# x=random.randint(100,size=(3,5))
# print(x)


# x=random.randint(100,size=(5))
# print(x)



# x=random.randint(100,size=(2,2,3,5))
# print(x)


# x=random.choice([4,5,6] , size=(5))
# print(x)


# x=random.choice([4,5,6] , size=(2,3,5))
# print(x)



import pandas as pd
 

# data=[10,20,30,40]
# s=pd.Series(data)

# print(s)


# data={ 

#     "Name":["Alice","Bob","Charlie","David"],
#      "Age":[24,27,22,32],
#     "City":["delhi","mumbai","chennai","kolkata"]
# }


# df=pd.DataFrame(data)

# print(df)




import numpy as np
arr=np.array([1,2,3,4,5])

s=pd.Series(arr)
print(s)


data={"math":99,"english":99}
s = pd.Series(data)
print(s)



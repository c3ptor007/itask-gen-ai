num1 = 200
# num2 =-200
# num3 = 300
#print(num1)
#print(num2)
#print(num3)
#print(type(num1))

# python is more accurate, while addding fractions
#f1 = 0.1
#f2 = 0.2
#f3 = f1 + f2
#print (f3)
#print(type(f3))

# complex numbers
# electrical enginnering, signal processing,physics,AI mathematics,scientific calculations
# have two parts 1) Real part 2) imaginary part

# C1 = 3 + 4J
# print(C1.real)
# print(C1.imag)
# print(type(C1))

# bolean
# True -1. fales -0 
# flag = True
# flag1 = False
# print(flag)
# print(flag1)
# print(type(flag))
# res1 = "Hello" if flag else "welcome"
# print(res1)
# res2 = "Hello" if flag1 else "welcome"
# print(res2)
# print(True + True)
# print(True + 1)
# #Print(True + False + 1 + 0 + True)
# #print(True / False) # Zero Division
# print(False /True) # 0.0
# print("1"+"True")

# list
# collection of "indexed" and "hetrogeneous" elements called as "list"
# "[]"
# "mutable"
# list1 = [10,20,30,40,50]
# print(list1[0],list1[-5])
# print(type(list1))
# list1[0] = 1000
# print(list1)


#Tuple
# collection of "indexed" and "hetrogeneous" elements called as "Tuple"
# ()
# Immutable
# t1 = (10,20,30,40,50,"Hello",True,10.1)
# print(t1[0])
# print(t1[-1])
# # t1[0] = 1000
# # print(t1)
# print(type(t1))

# dictionary
# data -- key & value pairs
# {}
# keys are "immutable"
# values are "mutable"

# d1 = {
#     "name" : "Hello",
#     "wish" : "Welcome"
# }
# print(d1)
# print(d1.keys())
# print(d1.values())
# print(d1.items())
# d1["name"] = "GenAI"
# print(d1)
# print(type(d1))

# set
# wont allows duplicates
# 1) {}  2) set()

# s1 = set()
# print(s1)
# print(type(s1))

# s2 = set([10,20,30,10,20,30])
# print(s2)

# s3 = set((10,20,30,10,20,30))
# print(s3)

# s4 = {}
# print(type(s4))

# s5 = {10,10}
# print(s5)


# # None
# x = None
# print(x)
# print(type(x))

# # Falsy -0,0.0 "", {}. [],(),set(),None,Flase
# print(bool(0),end=" ")
# print(bool({}))

# Truth 
# 1, -100 ,10.1 "Hello",[1,2],(10,20),{"name":"samba"}
# print(bool(-100))

# list1 = [10,20,30,40,50]
# tuple1 =(10,20,30,40,50)
# import sys
# print(sys.getsizeof(list1))
# print(sys.getsizeof(tuple1))

# ==(compare the values)
# "is" checking memory locations
# list1 =[10,20,30,40,50]
# list2 =[10,20,30,40,50]
# print(list1 == list2)
# print(list1 is list2)

# list1 =[10,20,30,40,50]
# list2 = list1
# print(list1  == list2)
# print(list1 is list2)


# x = 100
# y = 100
# print(x == y)
# print(x is y)


# x1 = 257
# x2 = 257
# print(x1 == x2)
# print(x1 is x2)
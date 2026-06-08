# Functions
# particular business logic called as functions
 # (OR)
#set of instructions also called as functions
# "def" is the keyword, used to declar the function
# "pass" is the keyword, representing "empty" functon

# no para - no return type
# def addition():
#     num1 = 200
#     num2 = 300
#     res = num1 + num2
#     print(res)
# addition()

# def addition():
#     num1 = 200
#     num2 = 300
#     res = num1 + num2
#     return res

# x = addition()
# print(x)

# with para -- No return type
# def addition(num1,num2):
#     res = num1 + num2
#     print(res)
# addition(200,100)

# with para -- withreturn type
# def addition(num1,num2):
#     res = num1 + num2
#     return res
# x = addition(200,100)
# print(x)

# multiplicatin
# no para - no return type
# no para - with return type
# with para - no return type
# with para - with return type

# #default Paramters
# def test_func(param1="Hello"):
#     print(param1)
# test_func()
# test_func("welcome")
# test_func(None)

# def test_func(param1="hello",param2="welcome"):
#     print(param1,param2)
# test_func()
# test_func(100,200)
# test_func(param2="python")
# test_func(param1="gen_AI")
# test_func(param2="Agentic AI", param1="FastAPI")

# def test_func(param1,param2,param3="welcome"):
#     print(param1,param2,param3)

# test_func(100,200)
# test_func(100,200,30)
# test_func(param2="gen",param1="Agen AI")
# test_func(param3=3,param2=2,param1=1)
# test_func(None,None,None)

# def test_func(*param1):
#     print(param1)
#     print(type(param1))

# test_func(10,20,30,40,50)
# test_func("python","fastapi","gen Ai",)
# test_func(None)

# def test_func(param1,param2,param3="hello",param4=()):
#     #par1,param2 - normal
#     #param3 - default
#     #param4 - tuple
#     print(param1,param2,param3,param4)
#  test_func(10,20,30,40,50,60)
# t1 = (10,20,30,40,50,60)

# def test_func(**param1):
#     print(param1)
#     print(type(param1))
# test_func(name="vasu",age=36)

def test_func(param1,param2,param3="Hello",param4="welcome",*param5,**param6):
    print(param1,param2,param3,param4,param5,param6)
#test_func(10,20,30,40,50,60,70,80,name="vasu")
test_func(param1=10,param2=20)
test_func(param1=10,param2=20,param3=30,param4=40,param5=(10,20,30,40,50),name="vasu")
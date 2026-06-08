# str - Collection of characters called as string
# 1) "" 2) '' 3) """"""
# """""" (Triple quotes) used to define paragraphs

str1 = "Gen AI"
print(str1)

str3 = """
    1) python Basic
    2) ModuleNotFoundError
       Note :4 months
"""
print(str3)

str4 = "Super AI"
print("upcoming sub is :%s" %str4)
ver = 2
print("current version is: %d" %ver)
print("upcoming sub is %s and latest version is %d" %(str4,ver))

str5 = "python"
print(str5[0],str5[-6])
print(str5[0:2]) # index 0 will include and index 2 will exclude
print(str5[4:]) # index 4 to end
print(str5[:3]) # index 0 will include and index 3 will exclude
print(str5[:: -1]) #  reverse
print(str5[-2:]) # -2 to end

name = "Vasu"
print("Upcoming Session on super AI by {}".format(name))
print("my self {} and i am going to teach {}".format("vasu","Super AI"))
print("my self {1} and i am going to teach {0}".format("vasu","Super AI"))
print("my self {key1} and i am going to teach {key2}".format(key2="vasu",key1="Super AI"))

current_indus = "Agentic AI"
sub = "quantun computing !!"
ver = 2
print(f"Trending Course is {sub}")
print(f"Current Trend is {current_indus} and Futuer is {sub} and {ver}")

x = "Hello"
y = "Welcome"
print(x,end=" | ")
print(y)

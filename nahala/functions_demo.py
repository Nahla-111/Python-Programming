#Greeting
def greet():
    print("Welcome to python function")

greet()
greet()
greet()
greet()

#Greeting with name
def greet_user(name):
    print("Hello,",name)

greet_user("hashim")
greet_user("jim")
greet_user("minari")
greet_user("kaoijo")

#square function
def square(num):
    return num*num
result = (square(5))
print("square=",result)

#max of two numbers
def get_max(a,b):
    if a > b:
        return a
    else:
        return b
max_value = get_max(30,80)
print("Maximum =",max_value)

#name
names = ["julia","john","jacob"]
for name in names:
    greet_user(name)

#function with default values
def greet_default( name = "Guest" ):
    print("Hello,",name)

greet_default()
greet_default("Grune")
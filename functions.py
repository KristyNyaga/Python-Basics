""" def my_function():
    print("Hello, world!")

my_function()

def salutation():
    hello = "Welcome to my YouTube channel!"
    print(hello)

salutation() """

""" def salute(name):
    print(f'Good morning {name}')

salute('bro') """

""" def salute():
    name = input("Enter name: ")
    print(f"Good morning {name}")

salute()

def person(age, name, gender):
    print(f"My name is {name}. I am {age} years old and I'm a {gender}")

person('Bob', 28, 'male')
 """

""" def product(x, y, z):
    result = x*y*z
    return result

print(product(2, 3, 4)) """

#testing return on string outputs
def salutation1():
    hello = "Welcome to my YouTube channel!"

print(salutation1()) #this prints None

def salutation2():
    hello = "Welcome to my YouTube channel!"
    return hello

print(salutation2())


#Write a function that calculates BMI of a person.
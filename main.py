print("Hello world")
# variables
name = 'Jolene'
age = 30

print(name)
print(age)

# Data Types
# 1. Integer
weight1 = 58
# 2. String
fname = "Joy"
height = "155.78"
# 3. Float
weight0 = 66.5
# 4. Boolean
is_boy = True
is_boy = False

# User Input
""" weight2 = input("What is your weight(kgs)? ")
name2 = input("What is your name? ")
print(name2, weight2)

print("My name is " +name2+ " and I weigh " +weight2+ " kgs.") #can only concatenate strings, when weight2 is int, TypeError
print(f"My name is {name2} and my weight is {weight2} kgs.") """

# Type Conversion
""" num1 = input("Enter your first number: ")
num2 = input("Enter your second number: ")
sum = int(num1) + int(num2)
print(sum) """

# algorithm that does summation of 5 values
""" i = 1
total = 0
while i <= 5:
    grade = float(input("Enter grade between 0-100: "))
    total += grade
    i += 1
# total = round(total, 2)
print(f"Your total score is {total}") """

total = 0
for i in range (5):
    grade = float(input("Enter grade between 0-100: "))
    total += grade
print(total)





""" #1. Write a program to accept two integer numbers from the user and calculate their product.
num1= int(input("Enter first number:"))
num2= int(input("Enter second number:"))
product= num1*num2
print(f"Product of {num1} and {num2} is {product}")
#print("Product is:", product) """

""" #2. Write a program to take three names as input from the user in a single call to the input() function.
names = [3]
for i in range (3):
    input("Enter a name:") """

""" 3.Write a Python program that: Asks the user to enter their first name and last name.
Combines the two names into one full name (with a space).
Prints a greeting message """
""" fname = input("Enter first name:")
lname = input("Enter last name:")
print(f"Hello {fname} {lname}")  """

"""4.Write a program that:
Asks the user to enter their age.
Converts the input to an integer.
Calculates and displays how old they will be next year. """

""" age = int(float(input("Enter your age:")))
print(f"Your age next year will be: {age + 1}") """

""" 5. Create variables to store the following:
Your name
Your age
Your favorite programming language
Then print a message using the variables """

""" name = input("Enter your name: ")
age = int(float(input("Enter your age: ")))
program = input("What is your favourite programming language? ")
print(f"Welcome {name}. Your are {age} years old and you're favorite programming language is {program}.") """

""" 6. Ask the user for their year of birth and the current year.
Calculate their age and print: """

""" birth_year = int(input("Hello. We will calculate your age! Enter your year of birth:"))
current_year = int(input("Enter current year:"))
age = current_year - birth_year
print(f"You are {age} years old!") """

""" _myvar = 5
print(f" my var is {_myvar}") """

#my-var is an illegal var name

""" 7. Write a program that:
Takes a user’s input for weight in kilograms.
Converts the input to a float.
Calculates the weight in grams and prints: """

""" kg_weight = float(input("Enter your weight in kilograms:"))
grams_weight = int(kg_weight * 1000)
print(f"Your weight in grams is {grams_weight} grams.") """

"""
print("12345")
print('12345')
print('L' * 10)
print(' |||| ')

"""

#Variables & Datatypes
"""
price = 10
price = 20
rating = 4.9
name = 'Lamia'
university = 'NUBTK'
age = 22
is_published = True

print(price)
print(rating)
print(name)
print(is_published)

print("University:", university)
print("Age:", age)

# Find the datatype of a variable:
# type() is a build in function . It tells us the data type of a variable.

print(type(university))
print(type(age))

"""

#We checked in a patient named John Smith.He's 20 years old and is a new patient..
"""
name = 'John Smith'
age = '20'
is_new = True

print(name)
print(age)
print(is_new)

"""

# getting input

"""
name = input("What's your name? ")
print(name)
print( name + " Welcome to your python learning journey!")

"""

# Ask two questions: person's name and favourite color.Then print a massage like "Mosh likes blue"

name = input("What's your name? ")
favourite_color = input("What's your favourite color? ")
print(name + " likes " + favourite_color)

# f-string : Another technique of attach string

print(f"{name} likes {favourite_color}")
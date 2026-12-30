# Type conversion.....
# 4 type conversion: int(),float(),str(),bool()..

"""
birth_year = input("Enter your Birth year: ")
age = 2026 - birth_year
print(age)
"""

birth_year = input("Enter your Birth year: ")
print(type(birth_year))
age = 2026 - int(birth_year)
print(type(age))
print(age)



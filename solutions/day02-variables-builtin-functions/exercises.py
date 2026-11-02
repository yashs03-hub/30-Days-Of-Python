# Day 2: 30 Days of python programming

# Level 1 — variables
first_name = 'Yash'
surname = 'Sewpaul'
full_name = 'Yash_Sewpaul'
print(first_name, surname, full_name)

print(len(first_name))
print(len(full_name))
print(len(first_name) < len(surname))

# Multiple variables on one line
country, city, age = 'England', 'Leicester', 24
print(country, city, age)

# Level 2 — arithmetic on num_one, num_two
num_one = 5
num_two = 4
total = num_one + num_two
diff = num_one - num_two
product = num_one * num_two
division = num_one / num_two
remainder = num_one % num_two
exp = num_one ** num_two
floor_division = num_one // num_two
print(total, diff, product, division, remainder, exp, floor_division)

# Circle, radius 30 meters
import math

radius = 30
area_of_circle = math.pi * radius ** 2
circum_of_circle = math.pi * radius * 2
print(area_of_circle)
print(circum_of_circle)

# type() checks
print(type(country))
print(type(age))
print(type(first_name))
print(type(city))

# help('keywords') prints Python's reserved words
help('keywords')

# input() — these four lines will pause and wait for you to type a response
first_name = input('What is your name: ')
surname = input('What is your surname: ')
country = input('What country are you from: ')
age = input('How old are you: ')
print(first_name, surname, age, country)

import math

# 1-3: age (int), height (float), complex number
age_str = '24'
age = int(age_str)

height = '6'
height = float(height)

a = 4 - 4j

# 4: triangle area
triangle_base = float(input('Enter base: '))
triangle_height = float(input('Enter height: '))
triangle_area = 0.5 * triangle_base * triangle_height
print(triangle_area)

# 5: triangle perimeter
side_a = float(input('Enter side_a: '))
side_b = float(input('Enter side_b: '))
side_c = float(input('Enter side_c: '))
perimeter = side_a + side_b + side_c
print(perimeter)

# 6: rectangle area/perimeter
length = float(input('Enter length: '))
width = float(input('Enter width: '))
rect_area = length * width
rect_perimeter = 2 * (length + width)
print(rect_area)
print(rect_perimeter)

# 7: circle area/circumference
circle_radius = float(input('Enter radius: '))
circle_area = math.pi * circle_radius * circle_radius
circle_circumference = 2 * math.pi * circle_radius
print(circle_area)
print(circle_circumference)

# 8: line y = 2x - 2 -> slope, y-intercept, x-intercept
m = 2
b = -2
slope_ex8 = m
y_intercept = b
x_intercept = -b / m
print(f'Slope: {slope_ex8}')
print(f'y-intercept: {y_intercept} (Point: (0, {y_intercept}))')
print(f'x-intercept: {x_intercept} (Point: ({x_intercept}, 0))')

# 9: slope and Euclidean distance between (2,2) and (6,10)
x1, y1 = 2, 2
x2, y2 = 6, 10
slope_ex9 = (y2 - y1) / (x2 - x1)
distance = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
print(f'Slope: {slope_ex9}')
print(f'Euclidean distance: {distance}')

# 10: compare the slopes from 8 and 9
slope_from_8 = 2
slope_from_9 = 2.0
print(slope_from_8 == slope_from_9)

# 11: y = x**2 + 6x + 9, find x where y = 0
x = -3
y = x ** 2 + 6 * x + 9
print(f'When x = {x}, y = {y}')

# 12: falsy length comparison ('python' and 'dragon' are both length 6)
print(len('python') != len('dragon'))

# 13: 'on' in both 'python' and 'dragon'
result_13 = ('on' in 'python') and ('on' in 'dragon')
print(result_13)

# 14: 'jargon' in the sentence
sentence = 'I hope this course is not full of jargon'
print('jargon' in sentence)

# 15: the course claims there's no 'on' in both, but there actually is
result_15 = ('on' in 'dragon') and ('on' in 'python')
print(result_15)

# 16: len('python') -> float -> str, with type checks along the way
val_int = len('python')
print(val_int, type(val_int))
val_float = float(val_int)
print(val_float, type(val_float))
val_str = str(val_float)
print(val_str, type(val_str))

# 17: check if a number is even
number = 14
is_even = number % 2 == 0
print(f'Is {number} even? {is_even}')

# 18: floor division of 7 by 3 vs int(2.7)
print(7 // 3 == int(2.7))

# 19: type('10') vs type(10)
print(type('10') == type(10))

# 20: int('9.8') can't parse directly - go through float() first
print(int(float('9.8')) == 10)

# 21: pay = hours * rate
hours = float(input('Enter hours: '))
rate = float(input('Enter rate per hour: '))
pay = hours * rate
print(pay)

# 22: seconds lived
years = int(input('Enter number of years you have lived: '))
seconds = years * 365 * 24 * 60 * 60
print(f'You have lived for {seconds} seconds.')

# 23: multiplication-power table - needs loops, deferred to Day 10

# Day 13: List Comprehension & Lambda

# 1: filter negative and zero
numbers = [-4, -3, -2, -1, 0, 2, 4, 6]
negative_and_zero = [n for n in numbers if n <= 0]
print(negative_and_zero)

# 2: flatten a list of lists
list_of_lists = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened_list = [num for sublist in list_of_lists for num in sublist]
print(flattened_list)

# 3: powers table
powers_table = [(i, i ** 0, i ** 1, i ** 2, i ** 3, i ** 4, i ** 5) for i in range(11)]
for row in powers_table:
    print(row)

# 4: flatten + transform country/city tuples
countries_tuples = [
    [('Finland', 'Helsinki')],
    [('Sweden', 'Stockholm')],
    [('Norway', 'Oslo')],
]
flattened_countries = [
    [country.upper(), country[:3].upper(), city.upper()]
    for sublist in countries_tuples
    for country, city in sublist
]
print(flattened_countries)

# 5: same source -> list of dicts
countries_dicts = [
    {'country': country.upper(), 'city': city.upper()}
    for sublist in countries_tuples
    for country, city in sublist
]
print(countries_dicts)

# 6: concatenate first/last names
names_tuples = [
    [('Asabeneh', 'Yetayeh')],
    [('David', 'Smith')],
    [('Donald', 'Trump')],
    [('Bill', 'Gates')],
]
full_names = [
    f'{first} {last}'
    for sublist in names_tuples
    for first, last in sublist
]
print(full_names)

# 7: lambda functions for slope / y-intercept / solving y
calculate_slope = lambda x1, y1, x2, y2: (y2 - y1) / (x2 - x1)
calculate_y_intercept = lambda m, x, y: y - (m * x)
solve_linear_y = lambda m, x, b: (m * x) + b

m = calculate_slope(0, 0, 2, 4)
b = calculate_y_intercept(m, 2, 4)
print(f'Slope (0,0) to (2,4): {m}')
print(f'Y-intercept with slope {m} passing through (2,4): {b}')
print(f'Value of y at x=5 for y = {m}x + {b}: {solve_linear_y(m, 5, b)}')

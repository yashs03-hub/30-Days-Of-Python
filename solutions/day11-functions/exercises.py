# Day 11: Functions
# Run from the repo root (python3 solutions/day11-functions/exercises.py) -
# Level 3's language/population functions load data/countries-data.py by a
# path relative to cwd.

import math
import keyword
import os

# Level 1

def add_two_numbers(a, b):
    return a + b

def area_of_circle(r):
    return math.pi * (r ** 2)

def add_all_nums(*args):
    total = 0
    for num in args:
        if not isinstance(num, (int, float)):
            return f"Error: '{num}' is not a valid number."
        total += num
    return total

def convert_celsius_to_fahrenheit(c):
    return (c * 9 / 5) + 32

def check_season(month):
    m = month.strip().capitalize()
    if m in ['September', 'October', 'November', 'Sep', 'Oct', 'Nov']:
        return 'Autumn'
    if m in ['December', 'January', 'February', 'Dec', 'Jan', 'Feb']:
        return 'Winter'
    if m in ['March', 'April', 'May', 'Mar', 'Apr']:
        return 'Spring'
    if m in ['June', 'July', 'August', 'Jun', 'Jul', 'Aug']:
        return 'Summer'
    return 'Unknown month'

def calculate_slope(x1, y1, x2, y2):
    if x2 == x1:
        return 'Undefined (vertical line)'
    return (y2 - y1) / (x2 - x1)

def solve_quadratic_eqn(a, b, c):
    if a == 0:
        return 'Not a quadratic equation (a cannot be 0)'
    d = (b ** 2) - (4 * a * c)
    if d > 0:
        x1 = (-b + math.sqrt(d)) / (2 * a)
        x2 = (-b - math.sqrt(d)) / (2 * a)
        return (x1, x2)
    elif d == 0:
        x = -b / (2 * a)
        return (x,)
    else:
        x1 = complex(-b / (2 * a), math.sqrt(abs(d)) / (2 * a))
        x2 = complex(-b / (2 * a), -math.sqrt(abs(d)) / (2 * a))
        return (x1, x2)

def print_list(lst):
    for item in lst:
        print(item)

def reverse_list(lst):
    reversed_lst = []
    for i in range(len(lst) - 1, -1, -1):
        reversed_lst.append(lst[i])
    return reversed_lst

def capitalize_list_items(lst):
    return [str(item).capitalize() for item in lst]

def add_item(lst, item):
    new_lst = list(lst)
    new_lst.append(item)
    return new_lst

def remove_item(lst, item):
    new_lst = list(lst)
    if item in new_lst:
        new_lst.remove(item)
    return new_lst

def sum_of_numbers(n):
    total = 0
    for i in range(n + 1):
        total += i
    return total

def sum_of_odds(n):
    total = 0
    for i in range(1, n + 1, 2):
        total += i
    return total

def sum_of_evens(n):
    total = 0
    for i in range(0, n + 1, 2):
        total += i
    return total

print(add_two_numbers(3, 4))
print(area_of_circle(10))
print(add_all_nums(2, 3, 5))
print(add_all_nums(2, 'x', 5))
print(convert_celsius_to_fahrenheit(100))
print(check_season('January'))
print(calculate_slope(2, 2, 6, 10))
print(solve_quadratic_eqn(1, -3, 2))
print(solve_quadratic_eqn(1, 2, 1))
print(solve_quadratic_eqn(1, 0, 1))
print_list(['a', 'b', 'c'])
print(reverse_list([1, 2, 3, 4, 5]))
print(reverse_list(['A', 'B', 'C']))
print(capitalize_list_items(['potato', 'tomato']))
print(add_item(['Potato', 'Tomato', 'Mango', 'Milk'], 'Meat'))
print(add_item([2, 3, 7, 9], 5))
print(remove_item(['Potato', 'Tomato', 'Mango', 'Milk'], 'Mango'))
print(remove_item([2, 3, 7, 9], 3))
print(sum_of_numbers(5))
print(sum_of_numbers(10))
print(sum_of_numbers(100))
print(sum_of_odds(10))
print(sum_of_evens(10))

# Level 2

def evens_and_odds(n):
    evens = 0
    odds = 0
    for i in range(n + 1):
        if i % 2 == 0:
            evens += 1
        else:
            odds += 1
    print(f'The number of odds are {odds}.')
    print(f'The number of evens are {evens}.')
    return (odds, evens)

def factorial(n):
    if n < 0:
        raise ValueError('Factorial is not defined for negative numbers.')
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

def is_empty(x):
    if hasattr(x, '__len__'):
        return len(x) == 0
    return x is None

def calculate_mean(lst):
    if not lst:
        return 0
    return sum(lst) / len(lst)

def calculate_median(lst):
    if not lst:
        return 0
    s = sorted(lst)
    n = len(s)
    mid = n // 2
    if n % 2 != 0:
        return s[mid]
    return (s[mid - 1] + s[mid]) / 2

def calculate_mode(lst):
    if not lst:
        return []
    counts = {}
    for item in lst:
        counts[item] = counts.get(item, 0) + 1
    max_count = max(counts.values())
    modes = [k for k, v in counts.items() if v == max_count]
    return modes[0] if len(modes) == 1 else modes

def calculate_range(lst):
    if not lst:
        return 0
    return max(lst) - min(lst)

def calculate_variance(lst):
    if not lst:
        return 0
    mean = calculate_mean(lst)
    return sum((x - mean) ** 2 for x in lst) / len(lst)

def calculate_std(lst):
    return math.sqrt(calculate_variance(lst))

def greet(name='Guest'):
    return f'Hello, {name}!'

def show_args(**kwargs):
    parts = [f'{key}: {value}' for key, value in kwargs.items()]
    print('Received: ' + ', '.join(parts))

evens_and_odds(100)
print(factorial(5))
print(factorial(0))
print(is_empty([]))
print(is_empty([1, 2]))
print(is_empty(''))
print(is_empty(None))

numbers = [4, 8, 6, 5, 3, 2, 8, 9, 2, 5]
print(calculate_mean(numbers))
print(calculate_median(numbers))
print(calculate_mode(numbers))
print(calculate_range(numbers))
print(calculate_variance(numbers))
print(calculate_std(numbers))

print(greet())
print(greet('Alice'))
show_args(name='Alice', age=30, city='New York')
show_args(name='Bob', pet='Fluffy, the bunny')

# Level 3

def is_prime(n):
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

def are_all_unique(lst):
    return len(lst) == len(set(lst))

def all_same_type(lst):
    if not lst:
        return True
    first_type = type(lst[0])
    return all(type(item) is first_type for item in lst)

def is_valid_variable(name):
    return (
        isinstance(name, str)
        and name.isidentifier()
        and not keyword.iskeyword(name)
    )

countries_data_file = (
    'data/countries-data.py'
    if os.path.exists('data/countries-data.py')
    else '../data/countries-data.py'
)
countries_data = eval(open(countries_data_file).read())

def most_spoken_languages(data=countries_data, top_n=10):
    frequency = {}
    for country in data:
        for lang in country['languages']:
            frequency[lang] = frequency.get(lang, 0) + 1
    return sorted(frequency.items(), key=lambda item: item[1], reverse=True)[:top_n]

def most_populated_countries(data=countries_data, top_n=10):
    sorted_countries = sorted(
        data, key=lambda c: c['population'], reverse=True
    )[:top_n]
    return [
        {'country': c['name'], 'population': c['population']}
        for c in sorted_countries
    ]

print(is_prime(7))
print(is_prime(10))
print(is_prime(1))
print(are_all_unique([1, 2, 3]))
print(are_all_unique([1, 2, 2]))
print(all_same_type([1, 2, 3]))
print(all_same_type([1, 'a', 3]))
print(all_same_type([]))
print(is_valid_variable('my_var'))
print(is_valid_variable('class'))
print(is_valid_variable('123abc'))
print(is_valid_variable(123))
print(most_spoken_languages())
print(most_populated_countries(top_n=5))

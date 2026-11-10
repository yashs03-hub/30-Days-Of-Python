# Day 10: Loops
# Run from the repo root (python3 solutions/day10-loops/exercises.py) -
# the Level 3 data-loading falls back to a relative path either way.

import os

# Level 1

# 1: 0 to 10, for then while
for i in range(11):
    print(i)

count = 0
while count <= 10:
    print(count)
    count += 1

# 2: 10 down to 0, for then while
for i in range(10, -1, -1):
    print(i)

count = 10
while count >= 0:
    print(count)
    count -= 1

# 3: triangle
for i in range(1, 8):
    print('#' * i)

# 4: 8x8 grid
for row in range(8):
    for col in range(8):
        print('#', end=' ')
    print()

# 5: multiplication table 0-10
for i in range(11):
    print(f'{i} x {i} = {i * i}')

# 6: iterate a list
tech_stack = ['Python', 'Numpy', 'Pandas', 'Django', 'Flask']
for item in tech_stack:
    print(item)

# 7: even numbers 0-100
for i in range(101):
    if i % 2 == 0:
        print(i)

# 8: odd numbers 0-100
for i in range(101):
    if i % 2 != 0:
        print(i)

# Level 2

# 1: sum 0-100
total_sum = 0
for i in range(101):
    total_sum += i
print(total_sum)

# 2: sum of evens and odds separately
sum_evens = 0
sum_odds = 0
for i in range(101):
    if i % 2 == 0:
        sum_evens += i
    else:
        sum_odds += i
print(sum_evens)
print(sum_odds)

# Level 3

countries_path = (
    'data/countries.py'
    if os.path.exists('data/countries.py')
    else '../data/countries.py'
)
countries_data_path = (
    'data/countries-data.py'
    if os.path.exists('data/countries-data.py')
    else '../data/countries-data.py'
)

# 1: countries containing 'land'
exec(open(countries_path).read())

land_countries = []
for country in countries:
    if 'land' in country:
        land_countries.append(country)
print(len(land_countries))
print(land_countries)

# 2: reverse a list using a loop
fruits = ['banana', 'orange', 'mango', 'lemon']
reversed_fruits = []
for i in range(len(fruits) - 1, -1, -1):
    reversed_fruits.append(fruits[i])
print(fruits)
print(reversed_fruits)

# 3: languages and population from countries-data.py
countries_data = eval(open(countries_data_path).read())

# 3a: total number of unique languages
unique_languages = set()
for country in countries_data:
    for lang in country['languages']:
        unique_languages.add(lang)
print(len(unique_languages))

# 3b: 10 most spoken languages
lang_frequency = {}
for country in countries_data:
    for lang in country['languages']:
        lang_frequency[lang] = lang_frequency.get(lang, 0) + 1

top_10_languages = sorted(
    lang_frequency.items(), key=lambda item: item[1], reverse=True
)[:10]

for rank, (lang, count) in enumerate(top_10_languages, start=1):
    print(f'{rank:2d}. {lang:<15} ({count} countries)')

# 3c: 10 most populated countries
top_10_populated = sorted(
    countries_data, key=lambda country: country['population'], reverse=True
)[:10]

for rank, country in enumerate(top_10_populated, start=1):
    print(f"{rank:2d}. {country['name']:<25} {country['population']:,}")

# Day 14: Higher Order Functions
# Level 3's language/population functions load data/countries.py and
# data/countries-data.py by a path relative to cwd, same convention as Day 11 -
# run from the repo root (python3 solutions/day14-higher-order-functions/exercises.py)
# or from inside this folder.

from functools import reduce
import os

# Level 1
# 1. map(f, iterable) -- applies f to every item, returns an iterator of
#    results. filter(f, iterable) -- evaluates boolean f on each item,
#    returns an iterator of items that returned True. reduce(f, iterable) --
#    progressively folds a sequence down to a single value by applying
#    f(accumulator, current).
# 2. Higher order function -- any function that accepts another function as
#    an argument and/or returns a function. Closure -- an inner function
#    that retains access to variables from its outer enclosing scope, even
#    after the outer function has finished executing. Decorator -- a design
#    pattern and syntax sugar (@decorator) that wraps a function, modifying
#    or extending its behavior without changing its source code.

countries = ['Estonia', 'Finland', 'Sweden', 'Denmark', 'Norway', 'Iceland']
names = ['Asabeneh', 'Lidiya', 'Ermias', 'Abraham']
numbers = list(range(1, 11))

def square(x):
    return x ** 2

def is_even(x):
    return x % 2 == 0

def add(x, y):
    return x + y

print(list(map(square, numbers)))
print(list(filter(is_even, numbers)))
print(reduce(add, numbers))

for c in countries:
    print(c)
for n in names:
    print(n)
for num in numbers:
    print(num)

# Level 2

upper_countries = list(map(lambda c: c.upper(), countries))
squared_numbers = list(map(lambda n: n ** 2, numbers))
upper_names = list(map(lambda n: n.upper(), names))
print(upper_countries)
print(squared_numbers)
print(upper_names)

countries_with_land = list(filter(lambda c: 'land' in c.lower(), countries))
countries_six_chars = list(filter(lambda c: len(c) == 6, countries))
countries_six_or_more = list(filter(lambda c: len(c) >= 6, countries))
countries_start_with_e = list(filter(lambda c: c.startswith('E'), countries))
print(countries_with_land)
print(countries_six_chars)
print(countries_six_or_more)
print(countries_start_with_e)

chained_result = reduce(
    lambda acc, x: acc + x,
    filter(lambda x: x % 2 == 0, map(lambda n: n ** 2, numbers)),
)
print(chained_result)

def get_string_lists(lst):
    return list(filter(lambda item: isinstance(item, str), lst))

mixed_sample = [1, 'Python', 3.14, 'Helsinki', True, 'Functions', 42]
print(get_string_lists(mixed_sample))

total_sum = reduce(lambda acc, x: acc + x, numbers)
print(total_sum)

def format_countries_sentence(country_list):
    head = reduce(lambda acc, c: f'{acc}, {c}', country_list[:-1])
    return f'{head}, and {country_list[-1]} are north European countries'

print(format_countries_sentence(countries))

countries_path = (
    'data/countries.py'
    if os.path.exists('data/countries.py')
    else '../data/countries.py'
)
exec(open(countries_path).read())

def categorize_countries(pattern, country_list=countries):
    return list(
        filter(lambda c: pattern.lower() in c.lower(), country_list)
    )

print(categorize_countries('stan'))
print(categorize_countries('island'))

def count_countries_by_starting_letter(country_list=countries):
    counts = {}
    for country in country_list:
        letter = country[0].upper()
        counts[letter] = counts.get(letter, 0) + 1
    return dict(sorted(counts.items()))

print(count_countries_by_starting_letter())

def get_first_ten_countries(country_list=countries):
    return country_list[:10]

def get_last_ten_countries(country_list=countries):
    return country_list[-10:]

print(get_first_ten_countries())
print(get_last_ten_countries())

# Level 3

countries_data_path = (
    'data/countries-data.py'
    if os.path.exists('data/countries-data.py')
    else '../data/countries-data.py'
)
countries_data = eval(open(countries_data_path).read())

sorted_by_name = sorted(countries_data, key=lambda c: c['name'])
sorted_by_capital = sorted(
    countries_data, key=lambda c: c.get('capital') or ''
)
sorted_by_population = sorted(
    countries_data, key=lambda c: c['population'], reverse=True
)
print([c['name'] for c in sorted_by_name[:3]])
print([f"{c['name']} ({c.get('capital')})" for c in sorted_by_capital[:3]])
print([f"{c['name']}: {c['population']:,}" for c in sorted_by_population[:3]])

def get_top_languages(data=countries_data, top_n=10):
    all_langs = reduce(lambda acc, c: acc + c['languages'], data, [])

    def tally_lang(acc, lang):
        acc[lang] = acc.get(lang, 0) + 1
        return acc

    lang_counts = reduce(tally_lang, all_langs, {})
    return sorted(
        lang_counts.items(), key=lambda item: item[1], reverse=True
    )[:top_n]

def get_top_populated_countries(data=countries_data, top_n=10):
    return sorted(data, key=lambda c: c['population'], reverse=True)[:top_n]

for rank, (lang, count) in enumerate(get_top_languages(), start=1):
    print(f'  {rank:2d}. {lang:<15} ({count} countries)')

for rank, c in enumerate(get_top_populated_countries(), start=1):
    print(f"  {rank:2d}. {c['name']:<25} {c['population']:,}")

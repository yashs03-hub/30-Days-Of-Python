# Day 5: Lists
# Run from the repo root (python3 solutions/day05-lists/exercises.py) -
# exercise 2 of Level 2 loads data/countries.py by a path relative to cwd.

# Level 1

# 1: empty list
empty_list = list()
print(empty_list)

# 2-4: a list with more than 5 items, its length, first/middle/last item
shoulder = ['humerus', 'acromion', 'coracoid', 'clavicle', 'glenoid']
print(len(shoulder))
first_item = shoulder[0]
middle_item = shoulder[2]
last_item = shoulder[-1]
print(first_item, middle_item, last_item)

# 5: mixed data types
mixed_data_types = ['Yash', 24, 6.0, False, 'Kirby Muxloe']
print(mixed_data_types)

# 6-13: it_companies
it_companies = ['Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']
print(it_companies)
print(len(it_companies))

first_company = it_companies[0]
middle_company = it_companies[len(it_companies) // 2]
last_company = it_companies[-1]
print(first_company, middle_company, last_company)

it_companies[0] = 'Meta'
print(it_companies)

it_companies.append('Tesla')
print(it_companies)

middle_index = len(it_companies) // 2
it_companies.insert(middle_index, 'Nvidia')
print(it_companies)

it_companies[1] = it_companies[1].upper()
print(it_companies)

# 14-20
joined_companies = '#; '.join(it_companies)
print(joined_companies)

print('Apple' in it_companies)
print('Spotify' in it_companies)

it_companies.sort()
print(it_companies)

it_companies.reverse()
print(it_companies)

first_three = it_companies[:3]
print(first_three)

last_three = it_companies[-3:]
print(last_three)

mid = len(it_companies) // 2
middle_companies = it_companies[mid:mid + 1]
print(middle_companies)

# 21-25
del it_companies[0]
print(it_companies)

mid = len(it_companies) // 2
del it_companies[mid - 1:mid + 1]
print(it_companies)

it_companies.pop()
print(it_companies)

it_companies.clear()
print(it_companies)

del it_companies

# 26-27
front_end = ['HTML', 'CSS', 'JS', 'React', 'Redux']
back_end = ['Node', 'Express', 'MongoDB']
joined_list = front_end + back_end
print(joined_list)

full_stack = joined_list.copy()
redux_index = full_stack.index('Redux')
full_stack.insert(redux_index + 1, 'Python')
full_stack.insert(redux_index + 2, 'SQL')
print(full_stack)

# Level 2

# 1: ages stats
ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]
ages.sort()
print(ages)

min_age = min(ages)
max_age = max(ages)
print(min_age, max_age)

ages.append(min_age)
ages.append(max_age)
ages.sort()
print(ages)

age_mid = len(ages) // 2
median = (ages[age_mid - 1] + ages[age_mid]) / 2
print(median)

average = sum(ages) / len(ages)
print(average)

age_range = max_age - min_age
print(age_range)

diff_min = abs(min_age - average)
diff_max = abs(max_age - average)
print(diff_min, diff_max)
print(diff_min > diff_max)

# 2-3: middle country, split in half
exec(open('data/countries.py').read())

country_mid_index = len(countries) // 2
middle_country = countries[country_mid_index]
print('Middle country:', middle_country)

split_point = (len(countries) + 1) // 2
first_half = countries[:split_point]
second_half = countries[split_point:]
print('First half count:', len(first_half))
print('Second half count:', len(second_half))

# 4: unpack first three + scandic
country_list = ['China', 'Russia', 'USA', 'Finland', 'Sweden', 'Norway', 'Denmark']
first, second, third, *scandic = country_list
print(first, second, third)
print(scandic)

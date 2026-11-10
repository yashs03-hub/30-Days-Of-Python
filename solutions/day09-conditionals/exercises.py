# Day 9: Conditionals

# Level 1

# 1: driving age check
age = int(input('Enter your age: '))
if age >= 18:
    print('You are old enough to learn to drive.')
else:
    years_needed = 18 - age
    print(f'You need {years_needed} more years to learn to drive.')

# 2: compare my_age and your_age
my_age = 24
your_age = int(input('Enter your age: '))
if your_age > my_age:
    diff = your_age - my_age
    unit = 'year' if diff == 1 else 'years'
    print(f'You are {diff} {unit} older than me.')
elif my_age > your_age:
    diff = my_age - your_age
    unit = 'year' if diff == 1 else 'years'
    print(f'I am {diff} {unit} older than you.')
else:
    print('We are the same age!')

# 3: compare two numbers
a = int(input('Enter number one: '))
b = int(input('Enter number two: '))
if a > b:
    print(f'{a} is greater than {b}')
elif a < b:
    print(f'{a} is smaller than {b}')
else:
    print(f'{a} is equal to {b}')

# Level 2

# 1: grade a score
score = int(input('Enter score: '))
if 90 <= score <= 100:
    print('Grade: A')
elif 80 <= score <= 89:
    print('Grade: B')
elif 70 <= score <= 79:
    print('Grade: C')
elif 60 <= score <= 69:
    print('Grade: D')
elif 0 <= score <= 59:
    print('Grade: F')
else:
    print('Invalid score entered. Please enter a value between 0 and 100.')

# 2: month -> season
month = input('Enter month: ').strip().capitalize()
if month in ['September', 'October', 'November', 'Sep', 'Oct', 'Nov']:
    print('The season is Autumn')
elif month in ['December', 'January', 'February', 'Dec', 'Jan', 'Feb']:
    print('The season is Winter')
elif month in ['March', 'April', 'May', 'Mar', 'Apr']:
    print('The season is Spring')
elif month in ['June', 'July', 'August', 'Jun', 'Jul', 'Aug']:
    print('The season is Summer')
else:
    print('Invalid month entered.')

# 3: add fruit if missing
fruits = ['banana', 'orange', 'mango', 'lemon']
fruit_choice = input('Enter a fruit: ').strip().lower()
if fruit_choice in fruits:
    print('That fruit already exists in the list')
else:
    fruits.append(fruit_choice)
    print('Modified list:', fruits)

# Level 3

person = {
    'first_name': 'Asabeneh',
    'last_name': 'Yetayeh',
    'age': 250,
    'country': 'Finland',
    'is_married': True,
    'skills': ['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address': {'street': 'Space street', 'zipcode': '02210'},
}

# 1: middle skill
if 'skills' in person and person['skills']:
    skills = person['skills']
    middle_skill = skills[len(skills) // 2]
    print(middle_skill)

# 2: has Python skill
if 'skills' in person:
    has_python = 'Python' in person['skills']
    print(has_python)

# 3: developer title from skills
if 'skills' in person:
    skills_set = set(person['skills'])

if skills_set == {'JavaScript', 'React'}:
    print('He is a front end developer')
elif {'React', 'Node', 'MongoDB'}.issubset(skills_set):
    print('He is a fullstack developer')
elif {'Node', 'Python', 'MongoDB'}.issubset(skills_set):
    print('He is a backend developer')
else:
    print('unknown title')

# 4: married + lives in Finland
if person.get('is_married') and person.get('country') == 'Finland':
    print(f"{person['first_name']} {person['last_name']} lives in {person['country']}. He is married.")

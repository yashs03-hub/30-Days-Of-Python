import math

# 1-2: concatenation
challenge = 'Thirty' + ' ' + 'Days' + ' ' + 'Of' + ' ' + 'Python'
print(challenge)
coding_for_all = 'Coding' + ' ' + 'For' + ' ' + 'All'
print(coding_for_all)

# 3-5: declare, print, length
company = 'Coding For All'
print(company)
print(len(company))

# 6-8: case methods
print(company.upper())
print(company.lower())
print(company.capitalize())
print(company.title())
print(company.swapcase())

# 9-10: slice first word, check membership
first_word = company[0:6]
print(first_word)
print('Coding' in company)
print(company.index('Coding'))
print(company.find('Coding'))

# 11-12: replace
print(company.replace('Coding', 'Python'))
sentence_12 = 'Python for Everyone'
print(sentence_12.replace('Everyone', 'All'))

# 13-14: split
print(company.split(' '))
companies = 'Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon'
print(companies.split(', '))

# 15-17: indexing
print(company[0])
last_index = len(company) - 1
print(last_index)
print(company[10])

# 18-19: acronyms
text_18 = 'Python For Everyone'
words_18 = text_18.split()
acronym_18 = words_18[0][0] + words_18[1][0] + words_18[2][0]
print(acronym_18)

text_19 = 'Coding For All'
words_19 = text_19.split()
acronym_19 = words_19[0][0] + words_19[1][0] + words_19[2][0]
print(acronym_19)

# 20-21: index of specific characters
print(company.index('C'))
print(company.index('F'))

# 22: rfind last occurrence
phrase_22 = 'Coding For All People'
print(phrase_22.rfind('l'))

# 23-25: first/last occurrence of 'because', slice the phrase between them
# (26/27 are exact duplicates of 23/25 in the course material - skipped)
sentence_23 = 'You cannot end a sentence with because because because is a conjunction'
first_because = sentence_23.find('because')
print(first_because)
last_because = sentence_23.rindex('because')
print(last_because)
start = sentence_23.find('because')
end = sentence_23.rindex('because') + len('because')
sliced_phrase = sentence_23[start:end]
print(sliced_phrase)

# 28-29: startswith / endswith
print(company.startswith('Coding'))
print(company.endswith('coding'))

# 30: strip whitespace
padded_str = '   Coding For All   '
cleaned_str = padded_str.strip()
print(cleaned_str)

# 31: isidentifier
print('30DaysOfPython'.isidentifier())
print('thirty_days_of_python'.isidentifier())

# 32: join
frameworks = ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']
print('# '.join(frameworks))

# 33: newline escape
print('I am enjoying this challenge.\nI just wonder what is next.')

# 34: tab escape
print('Name\tAge\tCountry\tCity')
print('Asabeneh\t250\tFinland\tHelsinki')

# 35: circle area, string formatting
radius = 10
area = math.pi * radius ** 2
print(f'The area of a circle with radius {radius} is {int(area)} meters square.')

# 36: arithmetic table, string formatting
a = 8
b = 6
print(f'{a} + {b} = {a + b}')
print(f'{a} - {b} = {a - b}')
print(f'{a} * {b} = {a * b}')
print(f'{a} / {b} = {a / b:.2f}')
print(f'{a} % {b} = {a % b}')
print(f'{a} // {b} = {a // b}')
print(f'{a} ** {b} = {a ** b}')

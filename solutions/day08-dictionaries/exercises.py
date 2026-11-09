# Day 8: Dictionaries

# 1: empty dictionary
dog = {}
print(dog)

# 2: add keys
dog['name'] = 'Buddy'
dog['color'] = 'Golden'
dog['breed'] = 'Golden Retriever'
dog['legs'] = 4
dog['age'] = 3
print('2. Populated dog dict:', dog)

# 3: student dictionary
student = {
    'first_name': 'Asabeneh',
    'last_name': 'Yetayeh',
    'gender': 'Male',
    'age': 24,
    'marital_status': 'Single',
    'skills': ['HTML', 'CSS', 'JavaScript'],
    'country': 'Finland',
    'city': 'Helsinki',
    'address': 'Main Street 123',
}
print(student)

# 4: length
print(len(student))

# 5: skills value and type
skills = student['skills']
print(skills)
print(type(skills))

# 6: modify skills by adding more
student['skills'].append('Python')
student['skills'].append('React')
print(student['skills'])

# 7: keys as a list
keys_list = list(student.keys())
print(keys_list)

# 8: values as a list
values_list = list(student.values())
print(values_list)

# 9: dictionary to list of tuples
items_list = list(student.items())
print(items_list)

# 10: delete one item
student.pop('marital_status')
print(student)

# 11: delete one of the dictionaries
del dog
print('11. dog dictionary deleted successfully')

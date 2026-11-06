# Day 6: Tuples

# Level 1

# 1: empty tuple
empty_tuple = ()
print(empty_tuple)

# 2-4: siblings
brothers = ('Michael', 'David')
sisters = ('Sarah', 'Emily')
print(brothers)
print(sisters)

siblings = brothers + sisters
print(siblings)
print(len(siblings))

# 5: add parents
parents = ('John', 'Mary')
family_members = parents + siblings
print(family_members)

# Level 2

# 1: unpack siblings and parents from family_members
father, mother, *unpacked_siblings = family_members
print(father, mother)
print(unpacked_siblings)

# 2: join fruits, vegetables, animal_products
fruits = ('apple', 'banana', 'orange')
vegetables = ('carrot', 'broccoli', 'spinach')
animal_products = ('milk', 'meat', 'cheese')
food_stuff_tp = fruits + vegetables + animal_products
print(food_stuff_tp)

# 3: tuple -> list
food_stuff_lt = list(food_stuff_tp)
print(food_stuff_lt)

# 4: middle item(s)
mid = len(food_stuff_lt) // 2
middle_item = food_stuff_lt[mid:mid + 1]
print(middle_item)

# 5: first three / last three
first_three = food_stuff_lt[:3]
last_three = food_stuff_lt[-3:]
print(first_three)
print(last_three)

# 6: delete food_stuff_tp completely
del food_stuff_tp

# 7: membership check
nordic_countries = ('Denmark', 'Finland', 'Iceland', 'Norway', 'Sweden')
print('Estonia' in nordic_countries)
print('Iceland' in nordic_countries)

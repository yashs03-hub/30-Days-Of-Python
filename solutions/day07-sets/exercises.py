# Day 7: Sets

# Level 1

it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}

# 1: length
print(len(it_companies))

# 2: add one item
it_companies.add('Twitter')
print(it_companies)

# 3: add multiple items
it_companies.update(['Netflix', 'Tesla', 'Spotify'])
print(it_companies)

# 4: remove one item
it_companies.remove('Apple')
print(it_companies)

# 5: remove() vs discard() - discard() is silent on a missing item,
# remove() raises a KeyError
it_companies.discard('NonExistent')
print('5. .discard() does not raise an error')

# Level 2

A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}

# 1: join
print('\n1. Join A and B (Union):', A.union(B))

# 2: intersection
print(A.intersection(B))

# 3: subset
print(A.issubset(B))

# 4: disjoint
print(A.isdisjoint(B))

# 5: union is commutative
print(A.union(B) == B.union(A))

# 6: symmetric difference
print(A.symmetric_difference(B))

# 7: delete both sets
del A
del B
print('7. Sets A and B deleted')

# Level 3

# 1: list vs set length
age = [22, 19, 24, 25, 26, 24, 25, 24]
age_set = set(age)
print(len(age))
print(len(age_set))
print('List is bigger because it contains duplicates (24, 25); sets remove duplicates')

# 2: string vs list vs tuple vs set
print('String: ordered, immutable sequence of characters')
print('List: ordered, mutable collection of items that allows duplicates and supports indexing')
print('Tuple: ordered, immutable collection of items that allows duplicates and supports indexing')
print('Set: unordered, mutable collection of unique items only (no duplicates, no indexing)')

# 3: unique words in the sentence
sentence = 'I am a teacher and I love to inspire and teach people.'
words = sentence.replace('.', '').split()
unique_words = set(words)
print(unique_words)
print(len(unique_words))

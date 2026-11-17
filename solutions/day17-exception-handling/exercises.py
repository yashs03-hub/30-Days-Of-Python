# Day 17: Exception handling / packing & unpacking

# 1. Unpack the first five countries into nordic_countries, the last two
# into es and ru.
names = ['Finland', 'Sweden', 'Norway', 'Denmark', 'Iceland', 'Estonia', 'Russia']
*nordic_countries, es, ru = names
print(nordic_countries)
print(es)
print(ru)

# Day 12: Modules
# user_id_gen_by_user() reads two input() values - run with piped stdin,
# e.g. printf '6\n3\n' | python3 solutions/day12-modules/exercises.py

import random
import string

# Level 1

def random_user_id():
    characters = string.ascii_letters + string.digits
    return ''.join(random.choices(characters, k=6))

def user_id_gen_by_user():
    char_count = int(input('Enter number of characters per ID: '))
    id_count = int(input('Enter number of IDs to generate: '))
    characters = string.ascii_letters + string.digits
    ids = []
    for _ in range(id_count):
        uid = ''.join(random.choices(characters, k=char_count))
        ids.append(uid)
        print(uid)
    return ids

def rgb_color_gen():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    return f'rgb({r},{g},{b})'

print(random_user_id())
print(rgb_color_gen())
user_id_gen_by_user()

# Level 2

def list_of_hexa_colors(n):
    hex_digits = '0123456789abcdef'
    return [f"#{''.join(random.choices(hex_digits, k=6))}" for _ in range(n)]

def list_of_rgb_colors(n):
    return [rgb_color_gen() for _ in range(n)]

def generate_colors(mode, n):
    mode = mode.strip().lower()
    if mode == 'hexa':
        return list_of_hexa_colors(n)
    elif mode == 'rgb':
        return list_of_rgb_colors(n)
    else:
        raise ValueError("Invalid mode. Supported modes are 'hexa' or 'rgb'.")

print(list_of_hexa_colors(3))
print(list_of_rgb_colors(3))
print(generate_colors('hexa', 2))
print(generate_colors('rgb', 2))

# Level 3

def shuffle_list(lst):
    copied_list = list(lst)
    random.shuffle(copied_list)
    return copied_list

def seven_random_unique_numbers():
    return random.sample(range(10), 7)

print(shuffle_list([1, 2, 3, 4, 5]))
print(seven_random_unique_numbers())

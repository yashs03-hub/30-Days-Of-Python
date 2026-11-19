# Day 18: Regular expressions

import re

# Level 1

# 1. Most frequent word in a paragraph
paragraph = (
    "I love teaching. If you do not love teaching what else can you love. "
    "I love Python if you do not love something which can give you all the "
    "capabilities to develop an application what else can you love."
)

def most_frequent_words_in_paragraph(text):
    words = re.findall(r"\b[A-Za-z]+\b", text)
    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return sorted([(count, word) for word, count in counts.items()], reverse=True)

word_frequencies = most_frequent_words_in_paragraph(paragraph)
print(word_frequencies)
for count, word in word_frequencies[:10]:
    print(f"  ({count}, '{word}')")

# 2. Distance between the two furthest particles
particle_text = (
    "The position of some particles on the horizontal x-axis are -12, -4, -3 "
    "and -1 in the negative direction, 0 at origin, 4 and 8 in the positive direction."
)
points = [int(n) for n in re.findall(r"-?\d+", particle_text)]
sorted_points = sorted(points)
distance = max(sorted_points) - min(sorted_points)
print(sorted_points)
print(f"Distance:         {max(sorted_points)} - ({min(sorted_points)}) = {distance}")

# Level 2

# 1. Valid Python variable name checker
def is_valid_variable(name):
    pattern = r"^[a-zA-Z_][a-zA-Z0-9_]*$"
    return bool(re.match(pattern, name))

test_identifiers = [
    "first_name",
    "first-name",
    "1first_name",
    "firstname",
    "_user_id",
    "total$",
]
for ident in test_identifiers:
    print(f"is_valid_variable('{ident}'): {is_valid_variable(ident)}")

# Level 3

# 1. Clean messy text, then find the three most frequent words
messy_sentence = (
    "%I $am@% a %tea@cher%, &and& I lo%#ve %tea@ching%;. "
    "There $is nothing; &as& mo@re rewarding as educa@ting &and& @emp%o@wering peo@ple. "
    ";I found tea@ching m%o@re interesting tha@n any other %jo@bs. "
    "%Do@es thi%s mo@tivate yo@u to be a tea@cher!?"
)

def clean_text(sentence):
    return re.sub(r"[^A-Za-z\s]", "", sentence)

def most_frequent_words(cleaned_text, top_n=3):
    words = cleaned_text.split()
    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return sorted([(count, word) for word, count in counts.items()], reverse=True)[:top_n]

cleaned_text = clean_text(messy_sentence)
print("Cleaned text:\n", cleaned_text)
print(most_frequent_words(cleaned_text))

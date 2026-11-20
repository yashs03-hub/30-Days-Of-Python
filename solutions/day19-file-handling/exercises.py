# Day 19: File handling
# Run from the repo root (python3 solutions/day19-file-handling/exercises.py)
# or from inside this folder - DATA_DIR resolves either way.

import json
import os
import re

DATA_DIR = "data" if os.path.exists("data") else "../data"

# Level 1

# 1. Line/word counts for the four speeches
speeches = [
    "obama_speech.txt",
    "michelle_obama_speech.txt",
    "donald_speech.txt",
    "melina_trump_speech.txt",
]
for speech_file in speeches:
    file_path = os.path.join(DATA_DIR, speech_file)
    with open(file_path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    total_lines = len(lines)
    total_words = sum(len(line.split()) for line in lines)
    print(f"{speech_file:<26} -> Lines: {total_lines:3d} | Words: {total_words:5d}")

# 2. Ten most spoken languages
def most_spoken_languages(filename, n=10):
    with open(filename, "r", encoding="utf-8") as f:
        countries_data = json.load(f)
    language_counts = {}
    for country in countries_data:
        for lang in country.get("languages", []):
            language_counts[lang] = language_counts.get(lang, 0) + 1
    return sorted(
        language_counts.items(), key=lambda item: item[1], reverse=True
    )[:n]

countries_json = os.path.join(DATA_DIR, "countries_data.json")
for rank, (lang, count) in enumerate(
    most_spoken_languages(countries_json, 10), start=1
):
    print(f"  {rank:2d}. {lang:<15} ({count} countries)")

# 3. Ten most populated countries
def most_populated_countries(filename, n=10):
    with open(filename, "r", encoding="utf-8") as f:
        countries_data = json.load(f)
    sorted_countries = sorted(
        countries_data,
        key=lambda country: country.get("population", 0),
        reverse=True,
    )[:n]
    return [
        {"country": c["name"], "population": c["population"]}
        for c in sorted_countries
    ]

for rank, c in enumerate(most_populated_countries(countries_json, 10), start=1):
    print(f"  {rank:2d}. {c['country']:<25} {c['population']:,}")

# Level 2

# 1. Incoming email addresses
email_file = os.path.join(DATA_DIR, "email_exchanges_big.txt")
with open(email_file, "r", encoding="utf-8") as f:
    email_text = f.read()
incoming_emails = re.findall(
    r"^From:?\s+([a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,})",
    email_text,
    re.MULTILINE,
)
unique_incoming_emails = set(incoming_emails)
print(f"Incoming email mentions: {len(incoming_emails)}")
print(f"Unique senders: {len(unique_incoming_emails)}")

# 2. find_most_common_words(file_or_string, n)
def find_most_common_words(file_or_string, n=10):
    if os.path.isfile(file_or_string):
        with open(file_or_string, "r", encoding="utf-8") as f:
            text = f.read()
    else:
        text = file_or_string
    words = re.findall(r"\b[A-Za-z]+\b", text.lower())
    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return sorted(
        [(count, word) for word, count in counts.items()], reverse=True
    )[:n]

# 3. Top 10 words for each of the four speeches
for speech_file in speeches:
    print(speech_file)
    top_words = find_most_common_words(os.path.join(DATA_DIR, speech_file), 10)
    for count, word in top_words:
        print(f"  ({count:3d}, '{word}')")

# 4. Text similarity between Michelle's and Melina's speeches
stop_words_file = os.path.join(DATA_DIR, "stop_words.py")
exec(open(stop_words_file, "r", encoding="utf-8").read())

def clean_text_words(text):
    return re.findall(r"\b[A-Za-z]+\b", text.lower())

def remove_support_words(words, stop_set):
    return [w for w in words if w not in stop_set]

def check_text_similarity(words_a, words_b):
    set_a = set(words_a)
    set_b = set(words_b)
    intersection = set_a.intersection(set_b)
    union = set_a.union(set_b)
    return len(intersection) / len(union) if union else 0.0

with open(
    os.path.join(DATA_DIR, "michelle_obama_speech.txt"), "r", encoding="utf-8"
) as f:
    michelle_clean = remove_support_words(clean_text_words(f.read()), stop_words)
with open(
    os.path.join(DATA_DIR, "melina_trump_speech.txt"), "r", encoding="utf-8"
) as f:
    melina_clean = remove_support_words(clean_text_words(f.read()), stop_words)

similarity = check_text_similarity(michelle_clean, melina_clean)
print(f"Shared unique keywords:     {len(set(michelle_clean) & set(melina_clean))}")
print(f"Jaccard similarity index:   {similarity:.4f} ({similarity * 100:.2f}%)")

# 5. Ten most repeated words in Romeo and Juliet
rj_file = os.path.join(DATA_DIR, "romeo_and_juliet.txt")
for count, word in find_most_common_words(rj_file, 10):
    print(f"  ({count:4d}, '{word}')")

# 6. Hacker News: Python / JavaScript / Java-but-not-JavaScript line counts
hn_file = os.path.join(DATA_DIR, "hacker_news.csv")
with open(hn_file, "r", encoding="utf-8") as f:
    hn_lines = f.readlines()

py_lines = sum(
    1 for line in hn_lines if re.search(r"python", line, re.IGNORECASE)
)
js_lines = sum(
    1 for line in hn_lines if re.search(r"javascript", line, re.IGNORECASE)
)
java_lines = sum(
    1
    for line in hn_lines
    if re.search(r"\bjava\b", line, re.IGNORECASE)
    and not re.search(r"javascript", line, re.IGNORECASE)
)
print(f"Lines mentioning Python:            {py_lines}")
print(f"Lines mentioning JavaScript:        {js_lines}")
print(f"Lines mentioning Java (without JS): {java_lines}")

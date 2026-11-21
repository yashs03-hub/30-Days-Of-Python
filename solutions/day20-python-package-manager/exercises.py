# Day 20: PIP / Python package manager
# Live network calls with graceful fallbacks to local data when a service
# is unreachable or has changed shape. requests and bs4 are preinstalled.

import json
import os
import re
import requests
from bs4 import BeautifulSoup

DATA_DIR = "data" if os.path.exists("data") else "../data"
headers = {"User-Agent": "Mozilla/5.0"}

# Exercise 1: ten most frequent words in Romeo and Juliet, fetched by URL
gutenberg_url = "https://www.gutenberg.org/files/1513/1513-0.txt"
try:
    response = requests.get(gutenberg_url, headers=headers, timeout=5)
    response.raise_for_status()
    rj_text = response.text
    print("Source: Fetched live from Project Gutenberg.")
except Exception as e:
    print(f"Live request unavailable ({e}); falling back to local file.")
    with open(
        os.path.join(DATA_DIR, "romeo_and_juliet.txt"), "r", encoding="utf-8"
    ) as f:
        rj_text = f.read()

rj_words = re.findall(r"\b[A-Za-z]+\b", rj_text.lower())
rj_counts = {}
for word in rj_words:
    rj_counts[word] = rj_counts.get(word, 0) + 1
top_10_rj = sorted(
    [(count, word) for word, count in rj_counts.items()], reverse=True
)[:10]
for count, word in top_10_rj:
    print(f"  ({count:4d}, '{word}')")

# Exercise 2 (cats API stats) skipped - api.thecatapi.com now requires a
# free API key that this environment doesn't have.

# Exercise 3: countries API - 10 largest countries, 10 most spoken
# languages, and the total number of distinct languages
restcountries_url = "https://restcountries.com/v3.1/all"
try:
    c_resp = requests.get(restcountries_url, headers=headers, timeout=5)
    c_resp.raise_for_status()
    payload = c_resp.json()
    if isinstance(payload, list) and len(payload) > 10:
        countries = payload
        print("Source: Live RestCountries v3.1.")
    else:
        raise ValueError("v3.1 endpoint deprecated/returned error object.")
except Exception as e:
    print(f"RestCountries notice ({e}); falling back to local dataset.")
    with open(
        os.path.join(DATA_DIR, "countries_data_long.json"), "r", encoding="utf-8"
    ) as f:
        countries = json.load(f)

valid_area_countries = [c for c in countries if c.get("area") is not None]
top_10_largest = sorted(
    valid_area_countries, key=lambda c: c.get("area", 0), reverse=True
)[:10]
for rank, c in enumerate(top_10_largest, start=1):
    c_name = (
        c["name"]["common"]
        if isinstance(c.get("name"), dict)
        else c.get("name", "Unknown")
    )
    print(f"  {rank:2d}. {c_name:<25} {c.get('area', 0):12,.0f} km²")

all_languages = {}
for c in countries:
    langs = c.get("languages")
    if isinstance(langs, dict):
        for lang_name in langs.values():
            all_languages[lang_name] = all_languages.get(lang_name, 0) + 1
    elif isinstance(langs, list):
        for l in langs:
            name = l["name"] if isinstance(l, dict) else l
            all_languages[name] = all_languages.get(name, 0) + 1

top_10_languages = sorted(
    all_languages.items(), key=lambda item: item[1], reverse=True
)[:10]
for rank, (lang, count) in enumerate(top_10_languages, start=1):
    print(f"  {rank:2d}. {lang:<20} ({count} countries)")
print(f"Total distinct languages: {len(all_languages)}")

# Exercise 4: UCI dataset titles via BeautifulSoup
# Note: archive.ics.uci.edu/datasets is now a client-rendered SvelteKit
# app - the full 600+ dataset catalog loads via JS/API calls after page
# load, so static requests+BeautifulSoup only ever sees whichever small
# set of links happen to be baked into the initial server-rendered HTML.
uci_url = "https://archive.ics.uci.edu/datasets"
try:
    uci_resp = requests.get(uci_url, headers=headers, timeout=5)
    uci_resp.raise_for_status()
    soup = BeautifulSoup(uci_resp.text, "html.parser")
except Exception as e:
    print(f"UCI request failed ({e}).")
    soup = None

dataset_anchors = soup.find_all("a", href=re.compile(r"/dataset/\d+/")) if soup else []
datasets = []
for a in dataset_anchors:
    title = a.get_text(strip=True)
    if title and title not in datasets:
        datasets.append(title)
print(f"Successfully scraped {len(datasets)} dataset titles from UCI:")
for title in datasets:
    print(f"  - {title}")

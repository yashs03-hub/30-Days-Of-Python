# Day 22: Web scraping
# requests and bs4 are preinstalled.
#
# Exercise 2 (UCI dataset table -> JSON) is skipped: the lesson's URL
# (archive.ics.uci.edu/ml/datasets.php) now redirects to the same
# client-rendered SvelteKit app hit on Day 20 - the full dataset catalog
# loads via JS/API calls after page load, so static requests+BeautifulSoup
# can't reach it. Same conclusion as Day 20's exercise 4.

import json
import re
import requests
from bs4 import BeautifulSoup

HEADERS = {'User-Agent': 'Mozilla/5.0'}

# Exercise 1: BU facts/stats -> JSON

BU_URL = 'https://www.bu.edu/president/boston-university-facts-stats/'


def clean(text):
    return ' '.join(text.split())


def scrape_bu_stats(url=BU_URL):
    response = requests.get(url, headers=HEADERS)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, 'html.parser')

    stats = []
    for inner in soup.find_all('div', class_='bu-stat-inner'):
        label = clean(inner.find('h3', class_='bu-stat-title').get_text())

        element = inner.find('div', class_='bu-stat-element')
        container = element.find('div', class_='bu-stat-value-container')
        classes = container.get('class', [])

        prefix_el = container.find('span', class_='bu-stat-prefix')
        suffix_el = container.find('span', class_='bu-stat-suffix')
        prefix = clean(prefix_el.get_text()) if prefix_el else ''
        number = clean(container.find('span', class_='bu-stat-value').get_text())
        suffix = clean(suffix_el.get_text()) if suffix_el else ''

        assert ('bu-stat-has-prefix-dollar' in classes) == (prefix == '$')
        assert ('bu-stat-has-suffix-plus' in classes) == (suffix == '+')

        stats.append({
            'label': label,
            'value': number,
            'prefix': prefix,
            'suffix': suffix,
            'display_value': f'{prefix}{number}{suffix}',
        })
    return stats


bu_stats = scrape_bu_stats()
with open('bu_stats.json', 'w', encoding='utf-8') as f:
    json.dump(bu_stats, f, indent=2, ensure_ascii=False)

print(f'Saved {len(bu_stats)} stats to bu_stats.json')
for stat in bu_stats:
    print(f'  {stat["display_value"]:>8}  {stat["label"]}')

# Exercise 3: US presidents table (Wikipedia) -> JSON

WIKI_URL = 'https://en.wikipedia.org/wiki/List_of_presidents_of_the_United_States'
N_COLUMNS = 8


def clean_cell(text):
    text = ' '.join(text.split())
    text = re.sub(r'\s*\[[^\]]*\]', '', text)
    text = re.sub(r'\(\s+', '(', text)
    text = re.sub(r'\s+\)', ')', text)
    text = re.sub(r'(?<=\w)- (?=\w)', '-', text)
    return text


def expand_cell(grid, row, col, cell):
    colspan = int(cell.get('colspan', 1))
    rowspan = int(cell.get('rowspan', 1))
    text = clean_cell(cell.get_text(' ', strip=True))
    for r in range(row, row + rowspan):
        for c in range(col, col + colspan):
            grid.setdefault((r, c), text if r == row else '')


def unique(items):
    return list(dict.fromkeys(item for item in items if item))


def scrape_us_presidents(url=WIKI_URL):
    response = requests.get(url, headers=HEADERS)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, 'html.parser')
    table = soup.find('table', {'class': 'wikitable'})

    grid = {}
    rows = table.find_all('tr')
    for row_index, tr in enumerate(rows):
        col = 0
        for cell in tr.find_all(['th', 'td'], recursive=False):
            while (row_index, col) in grid:
                col += 1
            expand_cell(grid, row_index, col, cell)
            col += int(cell.get('colspan', 1))

    def row_cells(row_index):
        return [grid.get((row_index, c), '') for c in range(N_COLUMNS)]

    presidents = []
    for i in range(1, len(rows)):
        cells = row_cells(i)
        no, name_cell, term = cells[0], cells[2], cells[3]
        parties = unique(cells[4:6])
        elections = unique([cells[6]])
        vice_presidents = unique([cells[7]])

        if no:
            open_idx = name_cell.index('(')
            close_idx = name_cell.rindex(')')
            record = {
                'no': int(no),
                'name': name_cell[:open_idx].strip(),
                'birth_death': name_cell[open_idx + 1:close_idx],
                'term': term,
                'party': parties,
                'elections': elections,
                'vice_presidents': vice_presidents,
            }
            term_note = name_cell[close_idx + 1:].strip()
            if term_note:
                record['note'] = term_note
            presidents.append(record)
        else:
            record = presidents[-1]
            record['elections'] = unique(record['elections'] + elections)
            record['vice_presidents'] = unique(
                record['vice_presidents'] + vice_presidents
            )
            record['party'] = unique(record['party'] + parties)

    presidents.sort(key=lambda p: p['no'])
    for p in presidents:
        p['elections'] = [e for e in p['elections'] if e != '–']
    return presidents


presidents = scrape_us_presidents()
with open('us_presidents.json', 'w', encoding='utf-8') as f:
    json.dump(presidents, f, indent=2, ensure_ascii=False)

print(f'\nSaved {len(presidents)} presidents to us_presidents.json\n')
for p in presidents:
    note = f' ({p["note"]})' if 'note' in p else ''
    print(f'{p["no"]:>2}. {p["name"]} ({p["birth_death"]}){note}'
          f' | {p["term"]} | elections: {", ".join(p["elections"])}'
          f' | VPs: {", ".join(p["vice_presidents"])}')

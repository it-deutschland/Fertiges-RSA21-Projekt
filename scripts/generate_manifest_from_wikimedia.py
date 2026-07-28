#!/usr/bin/env python3
"""
generate_manifest_from_wikimedia.py

Query Wikimedia Commons categories for SVG road signs in Germany and produce signs/signs_manifest.csv

This updated version adds a proper User-Agent, retries and backoff, and avoids 403/ratelimit errors by respecting Wikimedia's API usage guidelines.

Usage: python3 scripts/generate_manifest_from_wikimedia.py
Requires: requests
"""
import requests
import csv
import time
import os
import re
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

API = 'https://commons.wikimedia.org/w/api.php'
# Use underscore style for category title to be safe in API requests
START_CATEGORY = 'Category:SVG_road_signs_in_Germany'
OUTFILE = 'signs/signs_manifest.csv'

os.makedirs('signs', exist_ok=True)

seen_files = {}
next_id = 1001

# Configure a requests.Session with a sensible User-Agent and retries
session = requests.Session()
# Replace contact info with a real email/URL if available
session.headers.update({
    'User-Agent': 'Fertiges-RSA21-Projekt/1.0 (https://github.com/it-deutschland/Fertiges-RSA21-Projekt)'
})
retries = Retry(
    total=5,
    backoff_factor=1,
    status_forcelist=[429, 500, 502, 503, 504],
    allowed_methods=["GET", "POST"]
)
adapter = HTTPAdapter(max_retries=retries)
session.mount('https://', adapter)
session.mount('http://', adapter)


def sanitize_filename(title):
    # title is like 'File:Zeichen_267.svg' or 'Zeichen_267.svg'
    # remove 'File:' prefix
    name = title
    if name.lower().startswith('file:'):
        name = name.split(':', 1)[1]
    # replace spaces and slashes
    name = name.replace(' ', '_')
    # remove characters that are unsafe for local filenames
    name = re.sub(r'[^A-Za-z0-9_\-\.]', '', name)
    # limit length
    return name[:200]


def get_category_members(category):
    members = []
    cmcontinue = None
    while True:
        params = {
            'action': 'query',
            'format': 'json',
            'list': 'categorymembers',
            'cmtitle': category,
            'cmlimit': '500',
            'cmnamespace': '6'  # namespace 6 = files; we will still accept subcats returned as subcat type
        }
        if cmcontinue:
            params['cmcontinue'] = cmcontinue
        try:
            r = session.get(API, params=params, timeout=30)
            # Wikimedia might reject if missing origin param in some contexts; include it sometimes
            # but here a proper User-Agent and retries usually suffice
            r.raise_for_status()
        except requests.exceptions.HTTPError as e:
            print('HTTPError while querying category', category, e)
            # If 403 or 429, wait and retry a few times
            if r.status_code in (403, 429):
                print('Received', r.status_code, '— backing off for 10s and retrying...')
                time.sleep(10)
                continue
            else:
                raise
        except Exception as e:
            print('Network error while querying category', category, e)
            time.sleep(5)
            continue

        data = r.json()
        members.extend(data.get('query', {}).get('categorymembers', []))
        if 'continue' in data:
            cmcontinue = data['continue'].get('cmcontinue')
            # be polite
            time.sleep(0.1)
        else:
            break
    return members


def get_file_url(title):
    params = {
        'action': 'query',
        'format': 'json',
        'titles': title,
        'prop': 'imageinfo',
        'iiprop': 'url'
    }
    try:
        r = session.get(API, params=params, timeout=30)
        r.raise_for_status()
        data = r.json()
        pages = data.get('query', {}).get('pages', {})
        for p in pages.values():
            iinfo = p.get('imageinfo')
            if iinfo and len(iinfo) > 0:
                return iinfo[0].get('url')
    except Exception as e:
        print('Failed to get image URL for', title, '->', e)
    return None


# Traverse categories recursively
stack = [START_CATEGORY]
visited_cats = set()
collected_files = []

while stack:
    cat = stack.pop()
    if cat in visited_cats:
        continue
    visited_cats.add(cat)
    print('Scanning', cat)
    members = get_category_members(cat)
    for m in members:
        # The API sometimes returns type as 'file' or 'subcat'; ensure we handle both
        m_title = m.get('title')
        m_type = m.get('type')
        if not m_title:
            continue
        # Files in namespace 6 typically come back as 'File:...' and type 'file'
        if m_title.lower().endswith('.svg'):
            if m_title not in seen_files:
                seen_files[m_title] = True
                collected_files.append(m_title)
        elif m_title.startswith('Category:'):
            # push subcategory
            stack.append(m_title)

print('Found', len(collected_files), 'SVG files in category tree')

rows = []
for title in collected_files:
    url = get_file_url(title)
    name = title
    if name.lower().startswith('file:'):
        name = name.split(':', 1)[1]
    filename = sanitize_filename(name)
    rows.append((name, url, filename))
    # be polite to the API
    time.sleep(0.05)

# Write manifest
with open(OUTFILE, 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['id', 'name', 'source_url', 'filename'])
    idnum = next_id
    for name, url, filename in rows:
        writer.writerow([idnum, name, url if url else '', filename])
        idnum += 1

print('Wrote', OUTFILE, 'with', len(rows), 'entries')

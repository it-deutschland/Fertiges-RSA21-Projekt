#!/usr/bin/env python3
"""
generate_manifest_from_wikimedia.py

Query Wikimedia Commons categories for SVG road signs in Germany and produce signs/signs_manifest.csv

Usage: python3 scripts/generate_manifest_from_wikimedia.py
Requires: requests

This script will:
- Recursively traverse the main category 'SVG road signs in Germany' and relevant subcategories
- Collect files with .svg extension
- Query file info to obtain direct file URLs
- Write signs/signs_manifest.csv with columns: id,name,source_url,filename

Note: Some files on Commons may have filenames with characters that need sanitization for local storage. The script will create safe filenames.
"""
import requests
import csv
import time
import os
import re

API = 'https://commons.wikimedia.org/w/api.php'
START_CATEGORY = 'Category:SVG road signs in Germany'
OUTFILE = 'signs/signs_manifest.csv'

os.makedirs('signs', exist_ok=True)

seen_files = {}
next_id = 1001

def sanitize_filename(title):
    # title is like 'File:Zeichen_267.svg' or 'Zeichen_267.svg'
    # remove 'File:' prefix
    name = title
    if name.lower().startswith('file:'):
        name = name.split(':',1)[1]
    # replace spaces and slashes
    name = name.replace(' ', '_')
    name = re.sub(r'[^A-Za-z0-9_\-\.]', '', name)
    return name

def get_category_members(category):
    members = []
    cmcontinue = None
    while True:
        params = {
            'action': 'query',
            'format': 'json',
            'list': 'categorymembers',
            'cmtitle': category,
            'cmlimit': '500'
        }
        if cmcontinue:
            params['cmcontinue'] = cmcontinue
        r = requests.get(API, params=params, timeout=30)
        r.raise_for_status()
        data = r.json()
        members.extend(data.get('query', {}).get('categorymembers', []))
        if 'continue' in data:
            cmcontinue = data['continue'].get('cmcontinue')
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
    r = requests.get(API, params=params, timeout=30)
    r.raise_for_status()
    data = r.json()
    pages = data.get('query', {}).get('pages', {})
    for p in pages.values():
        iinfo = p.get('imageinfo')
        if iinfo and len(iinfo) > 0:
            return iinfo[0].get('url')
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
        mtype = m.get('type')
        title = m.get('title')
        if mtype == 'file':
            if title.lower().endswith('.svg'):
                if title not in seen_files:
                    seen_files[title] = True
                    collected_files.append(title)
        elif mtype == 'subcat':
            # category members from API give subcategory titles like 'Category:...'
            stack.append(title)
        # else ignore pages

print('Found', len(collected_files), 'SVG files in category tree')

rows = []
for title in collected_files:
    try:
        url = get_file_url(title)
    except Exception as e:
        print('Failed to get url for', title, e)
        url = None
    name = title
    if name.lower().startswith('file:'):
        name = name.split(':',1)[1]
    filename = sanitize_filename(name)
    rows.append((name, url, filename))
    time.sleep(0.1)

# Write manifest
with open(OUTFILE, 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['id','name','source_url','filename'])
    idnum = next_id
    for name, url, filename in rows:
        writer.writerow([idnum, name, url if url else '', filename])
        idnum += 1

print('Wrote', OUTFILE, 'with', len(rows), 'entries')

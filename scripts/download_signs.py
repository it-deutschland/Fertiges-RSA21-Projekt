#!/usr/bin/env python3
"""
download_signs.py
Reads signs/signs_manifest.csv and downloads each SVG into signs/.
Usage: python3 scripts/download_signs.py
Requires: requests
"""
import csv
import os
import requests

MANIFEST = 'signs/signs_manifest.csv'
OUTDIR = 'signs'

os.makedirs(OUTDIR, exist_ok=True)

with open(MANIFEST, newline='', encoding='utf-8') as f:
    reader = csv.DictReader(filter(lambda row: not row.startswith('#'), f))
    for row in reader:
        id_ = row['id']
        url = row['source_url']
        filename = row['filename']
        outpath = os.path.join(OUTDIR, filename)
        if os.path.exists(outpath):
            print(f'Skipping existing: {outpath}')
            continue
        try:
            print(f'Downloading {id_} from {url} -> {outpath}')
            r = requests.get(url, timeout=30)
            r.raise_for_status()
            # Basic sanitation: Ensure it's SVG
            if 'svg' not in r.headers.get('Content-Type','') and not r.text.lstrip().startswith('<svg'):
                print(f'Warning: downloaded file does not look like SVG (Content-Type={r.headers.get("Content-Type")})')
            with open(outpath, 'wb') as out:
                out.write(r.content)
        except Exception as e:
            print(f'Failed to download {url}: {e}')

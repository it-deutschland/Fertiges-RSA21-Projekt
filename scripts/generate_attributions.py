#!/usr/bin/env python3
"""
generate_attributions.py
Scans signs/signs_manifest.csv and signs/ directory and produces attributions/attributions.csv and ATTRIBUTIONS.md
"""
import csv
import os

MANIFEST = 'signs/signs_manifest.csv'
OUT_CSV = 'attributions/attributions.csv'
OUT_MD = 'ATRRIBUTIONS.md'
os.makedirs('attributions', exist_ok=True)

rows = []
with open(MANIFEST, newline='', encoding='utf-8') as f:
    reader = csv.DictReader(filter(lambda row: not row.startswith('#'), f))
    for row in reader:
        filename = row['filename']
        source = row['source_url']
        name = row.get('name','')
        filepath = os.path.join('signs', filename)
        exists = os.path.exists(filepath)
        rows.append({'filename': filename, 'name': name, 'source': source, 'exists': exists})

with open(OUT_CSV, 'w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=['filename','name','source','exists'])
    writer.writeheader()
    for r in rows:
        writer.writerow(r)

with open('ATTRIBUTIONS.md', 'w', encoding='utf-8') as f:
    f.write('# Attributions\n\n')
    f.write('This file lists sources for the SVG traffic signs included in this package.\n\n')
    for r in rows:
        f.write(f"- **{r['filename']}** ({r['name']}): {r['source']} — Present in repo: {r['exists']}\n")

print('Wrote', OUT_CSV, 'and ATTRIBUTIONS.md')

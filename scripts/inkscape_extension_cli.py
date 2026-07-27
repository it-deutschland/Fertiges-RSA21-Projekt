#!/usr/bin/env python3
"""
Ein einfaches CLI-Skript, das SVG-Symbole in eine Canvas-Datei einfügen kann.
Dies ist ein Platzhalter; für echte Inkscape-Integration bitte die `inkex`-Bibliothek verwenden.
"""
import sys
import argparse
from xml.etree import ElementTree as ET

parser = argparse.ArgumentParser(description='Platzhalter-Inkscape-Extension')
parser.add_argument('--place', help='place=key=path, z.B. sign=signs/stop.svg')
parser.add_argument('--x', type=float, default=0)
parser.add_argument('--y', type=float, default=0)
parser.add_argument('--output', default='out.svg')
args = parser.parse_args()

if args.place:
    # Einfache Demonstration: lade das Zeichen-SVG und kopiere den Inhalt in eine neue Datei
    try:
        key, path = args.place.split('=')
        tree = ET.parse(path)
        root = tree.getroot()
        out = ET.Element('svg', xmlns='http://www.w3.org/2000/svg')
        g = ET.SubElement(out, 'g')
        for child in list(root):
            g.append(child)
        out_tree = ET.ElementTree(out)
        out_tree.write(args.output)
        print(f"Symbol aus {path} wurde in {args.output} geschrieben.")
    except Exception as e:
        print('Fehler:', e)
        sys.exit(1)
else:
    print('Keine Aktion ausgeführt. Verwende --place.')

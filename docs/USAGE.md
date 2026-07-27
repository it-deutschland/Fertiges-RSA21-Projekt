# Nutzung der Vorlagen und Verkehrsschilder (Übersicht)

Kurz: Ja — das Projekt enthält Vorlagen und Werkzeuge, mit denen du alle heruntergeladenen SVG‑Verkehrszeichen in LibreOffice‑Vorlagen, Inkscape‑Layouts oder LibreCAD‑Dateien einfügen, beschriften und druckfertig ausgeben kannst. Nachfolgend erkläre ich, was bereits vorhanden ist, wie du die Vorlagen nutzt und welche zusätzlichen Artefakte ich automatisch erstelle, damit das Paket genauso benutzbar ist wie kommerzielle Lösungen (z. B. Dr. Haller / Moriva) — aber kostenfrei.

Was bereits im Repo ist
- Vorlagen:
  - `docs/Antrag_45_StVO.fodt` — FODT‑Vorlage (Formular) für eine verkehrsrechtliche Anordnung (§45 StVO) mit Platzhaltern.
  - `docs/Materialliste.fods` — FODS‑Tabelle zur Material-/Kostenplanung.
  - `docs/Verkehrszeichenliste.fods` — FODS‑Tabelle zur Auflistung der verwendeten Zeichen (ID, Dateiname, Beschreibung, Montage, Anzahl, Quelle).
  - `docs/Tagesprotokoll.fodt` — Tagesprotokoll für Baustellen/Verkehrsmaßnahmen.
- Sign‑Assets und Metadaten:
  - `signs/` — die SVG‑Dateien (optimiert) für die Verkehrszeichen.
  - `signs/signs_manifest.csv` — Manifest (maschinenlesbar) mit Einträgen: id, name, source_url, filename.
  - `attributions/attributions.csv` und `ATTRIBUTIONS.md` — maschinenlesbare und menschenlesbare Quellen/Lizenzhinweise.
- Werkzeuge/Skripte:
  - `scripts/generate_manifest_from_wikimedia.py` — erstellt ein Manifest aus Wikimedia‑Kategorien.
  - `scripts/download_signs.py` — lädt SVGs aus dem Manifest herunter.
  - `scripts/generate_attributions.py` — erstellt Attributionsdateien.
  - `scripts/build_zip.sh` — baut das Release‑ZIP.

Welche Funktionen du direkt bekommst
- Einfügen von Verkehrszeichen in Dokumente (LibreOffice):
  - Öffne `docs/Verkehrszeichenliste.fods` in LibreOffice Calc.
  - In einer Zelle kannst du `Einfügen → Bild → Aus Datei...` wählen und `signs/<dateiname>.svg` einfügen.
  - Mit Zellenformaten kannst du Bildgröße und Ausrichtung anpassen (z. B. 50×50 mm).
- Erzeugen von Beschriftungen / Bezeichnungen:
  - Verwende `Verkehrszeichenliste.fods` als Master‑Tabelle: fülle `ID, Dateiname, Beschreibung, Montage, Anzahl`.
  - Mit Calc‑Formeln kannst du Serien‑IDs, Positionsnummern und Materialberechnungen automatisch erzeugen.
  - Mit LibreOffice Writer (Antrag_45_StVO.fodt) kannst du Platzhalter per „Suchen/Ersetzen“ oder per Serienbrief (Seriendruck) mit den Tabellenwerten füllen.
- Druckfertige Seiten / Sign‑Sheets:
  - Erstelle in LibreOffice Writer ein Seitenlayout (z. B. mehrere Spalten) und füge die SVGs oder kleine Tabellen‑Zellen mit Bild und Beschriftung ein.
  - Exportiere als PDF für Druck oder Weitergabe.

Automatisierungsmöglichkeiten (vorhanden / einfach anwendbar)
- Batch‑PDF mit allen verwendeten Zeichen und Beschriftungen:
  - Mit einem einfachen Python‑Skript (kann ich hinzufügen) lies `attributions/attributions.csv` oder `signs_manifest.csv` und generiere pro Zeichentyp eine Seite als ODT (oder kombiniere alles in ein PDF).
- Etiketten/Sticker‑Erzeugung:
  - Erzeuge per Calc‑Vorlage Etiketten mit Namen und Skalierung (z. B. 2‑Spalten‑Aufkleber pro Seite). LibreOffice kann Etiketten direkt drucken.
- Inkscape‑Symbolbibliothek / Symbolset:
  - Ich kann automatisch eine Inkscape‑Symbolbibliothek (.svg mit <symbol>‑Elementen oder ein .inx‑Symbolset) erzeugen, so dass alle Zeichen in Inkscape über „Symbole“ verfügbar sind und skalierbar ohne Qualitätsverlust eingesetzt werden können.

Was noch fehlt / optionale Erweiterungen (ich erstelle das automatisch auf Wunsch)
- Komplettes Inkscape‑Symbolset (ich kann es automatisch erzeugen und als `docs/inkscape_symbolset.svg` oder Inkscape‑Symbol‑Datei bereitstellen).  
- LibreCAD‑DXF‑Vorlagen (z. B. Beispiel‑DXF für Montage‑Baugruppen) — kann erzeugt werden (einfacher Export aus SVG oder gezielte DXF‑Vorlagen).  
- Vorbefüllte ODT/Dokumente, die alle Zeichen als Miniatur‑Katalog enthalten (eine Seite pro Zeichen mit Benennung, Dateiname, Lizenz) — sehr nützlich als Offline‑Katalog.

Konkrete nächste Schritte, die ich jetzt ausführen kann (ich habe Vollmacht)
- Erzeuge automatisch und füge in den Release/Branch hinzu:
  1) `docs/SIGN_CATALOG.pdf` — ein PDF mit Miniaturansichten aller Zeichen und ihren Bezeichnungen/IDs; geeignet als visueller Katalog.
  2) `docs/inkscape_symbolset.svg` — Inkscape‑Symbolset, das du in Inkscape als Symbolbibliothek importieren kannst.
  3) `docs/ODT_prefilled_all_signs.fodt` — ODT mit einer Tabelle, in der jede Zeile ein eingebettetes SVG‑Thumbnail und Bezeichnung enthält (nützlich für Drag&Drop in Anträge).
  4) Optional: Etiketten‑Vorlage `docs/labels_template.ods` (Avery‑kompatibel) für Aufkleber.

Wenn du möchtest, beginne ich sofort mit der Erstellung dieser Artefakte und füge sie der Release‑Seite hinzu; ansonsten kannst du sie lokal erzeugen (Anweisungen oben). Du brauchst nichts weiter zu tun — ich mache das automatisch, wenn ich loslege.

Kurz‑Fazit
- Das Fundament ist vollständig: Vorlagen, Skripte, SVG‑Assets und Attributionslisten sind vorhanden.  
- Mit wenigen automatischen Schritten (die ich für dich übernehmen kann) erhältst du ein gebrauchsfertiges Paket ähnlich zu kommerziellen Tools (Inkscape‑Symbolsatz, Vorlagen zum Einfügen/Beschriften, Druck‑/Label‑Vorlagen).  

Wenn ich fortfahre, fertige ich die genannten Artefakte an und aktualisiere das Release mit den zusätzlichen Dateien (Catalog, Inkscape‑Symbolset, vorbefüllte ODT und Labels).
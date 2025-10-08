# 📁 Datei-Übersicht

## 🚀 Start-Dateien

### `start.bat` ⭐
**Wichtigste Datei - Hier starten!**
- Windows Batch-Skript zum automatischen Setup
- Prüft Python-Installation
- Erstellt virtuelle Umgebung
- Installiert alle Abhängigkeiten
- Startet die Anwendung

**Verwendung:**
```
Doppelklick auf start.bat
```

---

## 🐍 Python-Anwendungen

### `app_enhanced.py` ⭐
**Hauptanwendung - Erweiterte Version**
- Vollständige GUI mit Tkinter
- KI-gestützte PDF-Analyse
- Feldauswahl mit Beispielansicht
- Produktfilterung
- Excel-Export mit Kategorien
- ~600 Zeilen Python-Code

**Features:**
- ✅ Tab-basierte Navigation
- ✅ Beispieldaten-Vorschau
- ✅ Benutzerdefinierte Felder
- ✅ Erweiterte Filteroptionen
- ✅ Detailliertes Protokoll

**Verwendung:**
```bash
python app_enhanced.py
```

### `app.py`
**Basis-Anwendung - Einfache Version**
- Grundfunktionalität ohne erweiterte Features
- ~500 Zeilen Python-Code
- Gut für Verständnis der Kernlogik

**Verwendung:**
```bash
python app.py
```

### `test_installation.py`
**Installations-Test**
- Überprüft Python-Version
- Testet alle erforderlichen Pakete
- Zeigt fehlende Abhängigkeiten an

**Verwendung:**
```bash
python test_installation.py
```

---

## 📋 Konfigurations-Dateien

### `requirements.txt`
**Python-Abhängigkeiten**
```
PyMuPDF>=1.23.0        # PDF-Verarbeitung
openai>=1.12.0          # OpenAI API
pandas>=2.0.0           # Datenverarbeitung
openpyxl>=3.1.0         # Excel-Export
```

### `config.json` (wird automatisch erstellt)
**Anwendungs-Konfiguration**
```json
{
  "api_key": "ihr-openai-schlüssel",
  "last_pdf": "pfad/zur/letzten/pdf"
}
```
⚠️ **Nicht in Git committen!** (ist in .gitignore)

### `.gitignore`
**Git-Ignore-Regeln**
- Ignoriert virtuelle Umgebung
- Ignoriert config.json (enthält API-Schlüssel)
- Ignoriert generierte Excel-Dateien
- Ignoriert Python-Cache

---

## 📖 Dokumentations-Dateien

### `SCHNELLSTART.md` ⭐
**Für Eilige - 5-Minuten-Anleitung**
- Schnellste Methode zum Start
- Schritt-für-Schritt in 5 Minuten
- Checkliste vor dem Start
- Häufige Probleme & Lösungen

**Für wen:** Neue Benutzer, die sofort loslegen wollen

### `ANLEITUNG.md` ⭐
**Detaillierte Anleitung**
- Ausführliche Schritt-für-Schritt-Anleitung
- Alle Funktionen erklärt
- Tipps & Tricks
- Fehlerbehebung
- Kostenübersicht

**Für wen:** Benutzer, die alle Features verstehen wollen

### `README.md`
**Projekt-README (Englisch)**
- Projekt-Übersicht
- Installation
- Grundlegende Verwendung
- Features-Liste

**Für wen:** GitHub/Entwickler

### `PROJEKT_ÜBERSICHT.md`
**Technische Übersicht**
- Projektstruktur
- Technologie-Stack
- Architektur-Diagramme
- Komponenten-Beschreibung
- Zukünftige Erweiterungen

**Für wen:** Entwickler, technisch Interessierte

### `DATEIEN_ÜBERSICHT.md`
**Diese Datei**
- Übersicht aller Dateien
- Zweck jeder Datei
- Verwendungshinweise

---

## 📁 Verzeichnisse

### `venv/` (wird automatisch erstellt)
**Virtuelle Python-Umgebung**
- Isolierte Python-Installation
- Enthält alle installierten Pakete
- Wird von start.bat erstellt
- Nicht in Git committen

### `__pycache__/` (wird automatisch erstellt)
**Python-Cache**
- Kompilierte Python-Dateien
- Automatisch generiert
- Kann gelöscht werden
- Nicht in Git committen

---

## 📄 Daten-Dateien

### `PREISLISTE_PRICE LIST ITC_DE-EN 03.2025 neu.pdf`
**Beispiel-PDF**
- Italienische Kamine Preisliste
- Mehrsprachig (Deutsch/Englisch)
- Enthält: Produkte, Preise, technische Daten
- Perfekt zum Testen der Anwendung

### `*.xlsx` (werden erstellt)
**Generierte Excel-Dateien**
- Ausgabe der Datenextraktion
- Separate Sheets pro Kategorie
- Tabellarische Struktur
- Nicht in Git committen

---

## 🎯 Welche Datei wofür?

### Ich will die Anwendung starten:
```
→ start.bat (Doppelklick)
```

### Ich will verstehen, wie es funktioniert:
```
→ PROJEKT_ÜBERSICHT.md (Technisch)
→ app_enhanced.py (Code ansehen)
```

### Ich will die Anwendung nutzen:
```
→ SCHNELLSTART.md (5 Minuten)
→ ANLEITUNG.md (Detailliert)
```

### Ich will die Installation testen:
```
→ python test_installation.py
```

### Ich will den Code anpassen:
```
→ app_enhanced.py (Hauptcode)
→ requirements.txt (Abhängigkeiten)
```

### Ich will das Projekt verstehen:
```
→ README.md (Überblick)
→ PROJEKT_ÜBERSICHT.md (Details)
```

---

## 📊 Dateigrößen (ungefähr)

| Datei | Größe | Typ |
|-------|-------|-----|
| app_enhanced.py | ~25 KB | Python |
| app.py | ~20 KB | Python |
| ANLEITUNG.md | ~15 KB | Markdown |
| PROJEKT_ÜBERSICHT.md | ~18 KB | Markdown |
| SCHNELLSTART.md | ~8 KB | Markdown |
| README.md | ~8 KB | Markdown |
| requirements.txt | ~1 KB | Text |
| start.bat | ~3 KB | Batch |
| test_installation.py | ~3 KB | Python |
| .gitignore | ~1 KB | Text |
| PREISLISTE...pdf | ~2 MB | PDF |

**Gesamt (ohne venv):** ~2.1 MB

---

## 🔄 Arbeitsablauf mit den Dateien

### 1. Erstes Setup
```
1. start.bat ausführen
   └─> Erstellt venv/
   └─> Installiert Pakete aus requirements.txt
   └─> Startet app_enhanced.py
   └─> Erstellt config.json
```

### 2. Tägliche Nutzung
```
1. start.bat (oder direkt: python app_enhanced.py)
2. PDF laden
3. Daten extrahieren
4. Excel-Datei speichern
```

### 3. Probleme beheben
```
1. test_installation.py ausführen
2. ANLEITUNG.md → Fehlerbehebung lesen
3. Protokoll in der App prüfen
```

### 4. Projekt teilen
```
✅ Teilen:
- Alle .py Dateien
- Alle .md Dateien
- requirements.txt
- start.bat
- .gitignore

❌ NICHT teilen:
- venv/ (zu groß, wird neu erstellt)
- config.json (enthält API-Schlüssel!)
- __pycache__/ (wird neu erstellt)
- *.xlsx (generierte Dateien)
```

---

## 🔐 Sicherheit & Privatsphäre

### Sensible Dateien:
- ⚠️ **config.json** - Enthält API-Schlüssel
- ⚠️ ***.xlsx** - Könnte vertrauliche Daten enthalten
- ⚠️ ***.pdf** - Original-Dokumente

### Geschützt durch .gitignore:
- ✅ config.json
- ✅ venv/
- ✅ *.xlsx
- ✅ __pycache__/

### Best Practices:
1. **API-Schlüssel nie teilen**
2. **config.json nie committen**
3. **Vertrauliche PDFs nicht in Git**
4. **Excel-Dateien lokal halten**

---

## 📝 Zusammenfassung

### Wichtigste Dateien:
1. **start.bat** - Zum Starten
2. **app_enhanced.py** - Hauptanwendung
3. **SCHNELLSTART.md** - Schnelle Einführung
4. **ANLEITUNG.md** - Detaillierte Hilfe

### Zum Verstehen:
- **PROJEKT_ÜBERSICHT.md** - Technische Details
- **README.md** - Projekt-Übersicht
- **DATEIEN_ÜBERSICHT.md** - Diese Datei

### Zum Entwickeln:
- **app.py** / **app_enhanced.py** - Code
- **requirements.txt** - Abhängigkeiten
- **test_installation.py** - Tests

---

**Tipp:** Beginnen Sie mit `SCHNELLSTART.md` und `start.bat` für den schnellsten Einstieg!
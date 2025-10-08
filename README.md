# PDF zu Excel Extraktor mit KI

Eine leistungsstarke Windows-Anwendung zur Extraktion von Produktdaten aus PDF-Preislisten in Excel-Dateien mit OpenAI GPT-4o.

## 🎯 Funktionen

- ✅ **KI-gestützte Extraktion**: Verwendet OpenAI GPT-4o zur intelligenten Datenextraktion
- 📄 **PDF-Analyse**: Automatische Erkennung von Produkten, Preisen und technischen Daten
- 🔍 **Produktfilterung**: Filtern nach Artikelnummer oder Produktname
- 📊 **Excel-Export**: Organisierte Ausgabe mit separaten Sheets für ähnliche Produkte
- 🇩🇪 **Deutsche Oberfläche**: Vollständig auf Deutsch
- 💾 **API-Schlüssel-Speicherung**: Sichere lokale Speicherung der OpenAI API-Schlüssel
- ⚙️ **Flexible Optionen**: Überspringen von Text-Seiten, Mehrfachauswahl von Produkten

## 📋 Voraussetzungen

- Windows 10 oder höher
- Python 3.8 oder höher ([Download](https://www.python.org/downloads/))
- OpenAI API-Schlüssel ([Hier registrieren](https://platform.openai.com/))

## 🚀 Installation & Start

### Methode 1: Automatischer Start (Empfohlen)

1. **Doppelklick auf `start.bat`**
   - Das Skript prüft automatisch Python
   - Erstellt eine virtuelle Umgebung
   - Installiert alle Abhängigkeiten
   - Startet die Anwendung

### Methode 2: Manuelle Installation

```bash
# 1. Virtuelle Umgebung erstellen
python -m venv venv

# 2. Virtuelle Umgebung aktivieren
venv\Scripts\activate

# 3. Abhängigkeiten installieren
pip install -r requirements.txt

# 4. Anwendung starten
python app.py
```

## 📖 Anleitung

### 1. API-Schlüssel einrichten

1. Öffnen Sie die Anwendung
2. Geben Sie Ihren OpenAI API-Schlüssel ein
3. Klicken Sie auf "Speichern"

### 2. PDF-Datei laden

1. Klicken Sie auf "PDF wählen"
2. Wählen Sie Ihre PDF-Preisliste aus
3. Klicken Sie auf "Analysieren"

### 3. Produkte auswählen

1. Die Anwendung zeigt alle gefundenen Produkte an
2. Wählen Sie die gewünschten Produkte aus (Mehrfachauswahl möglich)
3. Optional: Filtern Sie nach Artikelnummer oder Produktname

### 4. Daten extrahieren

1. Klicken Sie auf "Daten extrahieren"
2. Die KI analysiert die ausgewählten Produkte
3. Warten Sie auf die Bestätigung

### 5. Nach Excel exportieren

1. Klicken Sie auf "Nach Excel exportieren"
2. Wählen Sie den Speicherort
3. Die Excel-Datei wird erstellt mit:
   - Separaten Sheets für jedes Produkt
   - Alle extrahierten Daten in tabellarischer Form

## 🎨 Funktionen im Detail

### Produktfilterung

- **Artikelnummer**: Geben Sie eine Artikelnummer ein, um nur passende Produkte zu extrahieren
- **Produktname**: Filtern Sie nach bestimmten Produktnamen

### Text-Seiten überspringen

- Aktivieren Sie diese Option, um reine Textseiten (ohne Produktdaten) zu überspringen
- Spart Zeit und API-Kosten

### Mehrfach-Sheets in Excel

- Produkte mit ähnlicher Struktur werden im gleichen Sheet gruppiert
- Jedes Sheet erhält einen aussagekräftigen Namen
- Automatische Spaltenüberschriften aus den extrahierten Daten

## 📁 Projektstruktur

```
PDF-Extraktor/
├── app.py              # Hauptanwendung
├── requirements.txt    # Python-Abhängigkeiten
├── start.bat          # Windows-Start-Skript
├── config.json        # Konfigurationsdatei (wird automatisch erstellt)
├── README.md          # Diese Datei
└── venv/             # Virtuelle Umgebung (wird automatisch erstellt)
```

## 🔧 Konfiguration

Die Konfiguration wird automatisch in `config.json` gespeichert:

```json
{
  "api_key": "ihr-openai-api-schlüssel",
  "last_pdf": "pfad/zur/letzten/pdf"
}
```

## 💡 Tipps

1. **API-Kosten**: Die Anwendung verwendet GPT-4o. Beachten Sie die OpenAI-Preise
2. **Große PDFs**: Bei vielen Seiten kann die Analyse einige Minuten dauern
3. **Produkterkennung**: Die KI erkennt automatisch Produktnamen und Strukturen
4. **Filter**: Nutzen Sie Filter, um nur relevante Produkte zu extrahieren

## ⚠️ Bekannte Einschränkungen

- Nur Windows-Systeme (aufgrund .bat-Datei)
- Benötigt stabile Internetverbindung für OpenAI API
- PDF-Dateien sollten Text enthalten (keine reinen Bilder)

## 🐛 Fehlerbehebung

### "Python ist nicht installiert"
- Installieren Sie Python von [python.org](https://www.python.org/)
- Aktivieren Sie "Add Python to PATH" bei der Installation

### "API-Schlüssel ungültig"
- Überprüfen Sie Ihren OpenAI API-Schlüssel
- Stellen Sie sicher, dass Sie Guthaben haben

### "Keine Produkte gefunden"
- Überprüfen Sie, ob die PDF Text enthält
- Versuchen Sie eine andere PDF-Datei
- Passen Sie die Filter an

## 📝 Lizenz

Dieses Projekt ist für den persönlichen und kommerziellen Gebrauch frei verfügbar.

## 🤝 Support

Bei Problemen oder Fragen:
1. Überprüfen Sie die Fehlermeldungen im Protokoll-Bereich
2. Stellen Sie sicher, dass alle Abhängigkeiten installiert sind
3. Prüfen Sie Ihre Internetverbindung

## 🔄 Updates

Um die Anwendung zu aktualisieren:

```bash
# Aktivieren Sie die virtuelle Umgebung
venv\Scripts\activate

# Aktualisieren Sie die Pakete
pip install --upgrade -r requirements.txt
```

---

**Version**: 1.0.0  
**Entwickelt für**: Windows-Systeme  
**Sprache**: Deutsch  
**KI-Model**: OpenAI GPT-4o
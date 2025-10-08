# 📖 Detaillierte Anleitung - PDF zu Excel Extraktor

## 🚀 Schnellstart

1. **Doppelklick auf `start.bat`** - Das war's! Die Anwendung wird automatisch eingerichtet und gestartet.

## 📝 Schritt-für-Schritt Anleitung

### 1️⃣ API-Schlüssel einrichten

#### OpenAI API-Schlüssel erhalten:
1. Gehen Sie zu [https://platform.openai.com/](https://platform.openai.com/)
2. Registrieren Sie sich oder melden Sie sich an
3. Navigieren Sie zu "API Keys" in den Einstellungen
4. Klicken Sie auf "Create new secret key"
5. Kopieren Sie den generierten Schlüssel (beginnt mit "sk-...")

#### In der Anwendung:
1. Fügen Sie den API-Schlüssel in das Feld "API Schlüssel" ein
2. Klicken Sie auf "💾 Speichern"
3. Der Schlüssel wird sicher lokal gespeichert

> **Hinweis**: Der API-Schlüssel wird nur lokal in der Datei `config.json` gespeichert und niemals übertragen außer an OpenAI für die KI-Anfragen.

### 2️⃣ PDF-Datei laden

1. Klicken Sie auf "📁 PDF wählen"
2. Wählen Sie Ihre PDF-Preisliste aus
3. Klicken Sie auf "🔍 Analysieren"

**Die Anwendung wird:**
- Alle Seiten der PDF extrahieren
- Text, Tabellen und Bilder erkennen
- Mit KI alle Produkte identifizieren
- Eine Liste aller gefundenen Produkte anzeigen

### 3️⃣ Optionen einstellen

#### Nur-Text-Seiten überspringen:
- ✅ **Aktiviert** (empfohlen): Überspringt Seiten ohne Produktdaten (spart Zeit und Kosten)
- ❌ **Deaktiviert**: Analysiert alle Seiten

#### Produktfilter (optional):
- **Artikelnummer**: Nur Produkte mit dieser Nummer extrahieren
- **Produktname**: Nur Produkte mit diesem Namen extrahieren
- Leer lassen für alle Produkte

### 4️⃣ Produkte auswählen

Nach der Analyse sehen Sie alle gefundenen Produkte:

```
Yulia (Pelletöfen)
Piro2 (Pelletöfen)
Dida Idro (Heizöfen)
Kubicalor2 Piana (Kamineinsätze)
...
```

**Aktionen:**
- **Einzelauswahl**: Klicken Sie auf ein Produkt
- **Mehrfachauswahl**: Strg + Klick für mehrere Produkte
- **Alle auswählen**: Klicken Sie auf "✅ Alle auswählen"
- **Beispiel anzeigen**: Klicken Sie auf "🔬 Beispiel anzeigen" um Felder zu sehen

### 5️⃣ Felder auswählen (Optional aber empfohlen)

Nach dem Klick auf "🔬 Beispiel anzeigen":

1. Die KI analysiert das erste gefundene Produkt
2. Zeigt alle verfügbaren Datenfelder an:
   ```
   produktname: Yulia
   artikelnummer: 1067710
   preis: 190€
   leistung_kw: 6,9
   maße: 46x49x97 cm
   gewicht: 88 kg
   ...
   ```
3. **Wählen Sie die gewünschten Felder aus**
4. Klicken Sie "✅ Alle Felder auswählen" oder wählen Sie einzeln

**Vorteile:**
- ✅ Nur relevante Daten werden extrahiert
- ✅ Schnellere Verarbeitung
- ✅ Geringere API-Kosten
- ✅ Übersichtlichere Excel-Datei

### 6️⃣ Daten extrahieren

1. Klicken Sie auf "🚀 Daten extrahieren"
2. Die KI extrahiert alle ausgewählten Daten
3. Fortschritt wird im Protokoll angezeigt

**Während der Extraktion:**
```
🔄 Extrahiere: Yulia
🔄 Extrahiere: Piro2
🔄 Extrahiere: Dida Idro
...
✅ 15 Datensätze erfolgreich extrahiert
```

### 7️⃣ Excel-Export

1. Klicken Sie auf "💾 Nach Excel exportieren"
2. Wählen Sie Speicherort und Dateiname
3. Die Excel-Datei wird erstellt

**Excel-Struktur:**
- **Separate Sheets** für jede Produktkategorie
- **Spalten** für jedes extrahierte Feld
- **Zeilen** für jedes gefundene Produkt/Variante

Beispiel Excel-Struktur:
```
Sheet: Pelletöfen
┌────────────┬──────────────┬────────┬──────────┬────────┐
│ Produktname│ Artikelnummer│ Preis €│ Leistung │ Maße   │
├────────────┼──────────────┼────────┼──────────┼────────┤
│ Yulia      │ 1067710      │ 190    │ 6,9 kW   │46x49x97│
│ Piro2      │ 8147301      │ 1.500  │ 6,9 kW   │46x49x102│
└────────────┴──────────────┴────────┴──────────┴────────┘
```

## 🎯 Erweiterte Funktionen

### Benutzerdefinierte Felder

Wenn ein Feld fehlt:
1. Gehen Sie zum Tab "📋 Feldauswahl"
2. Klicken Sie auf "➕ Benutzerdefiniertes Feld"
3. Geben Sie den Feldnamen ein (z.B. "Garantie", "Herkunftsland")
4. Die KI versucht diese Information zu finden

### Mehrere Excel-Exports

Sie können mehrere Exports durchführen:
1. Wählen Sie andere Produkte
2. Wählen Sie andere Felder
3. Exportieren Sie mit anderem Namen

### Verschiedene PDFs

Die Anwendung merkt sich:
- ✅ Den API-Schlüssel
- ✅ Die zuletzt verwendete PDF
- ✅ Kann beliebig viele verschiedene PDFs verarbeiten

## ⚙️ Technische Details

### Unterstützte PDF-Inhalte:
- ✅ Text
- ✅ Tabellen
- ✅ Eingebettete Bilder (Texterkennung)
- ✅ Mehrspaltige Layouts
- ✅ Deutsche und englische Texte

### KI-Modell:
- **GPT-4o** (neuestes OpenAI-Modell)
- Hochpräzise Datenextraktion
- Versteht Kontext und Beziehungen
- Mehrsprachig (Deutsch/Englisch)

### Datenextraktion:
- **Intelligente Mustererkennung**
- **Automatische Feldidentifikation**
- **Strukturierte JSON-Ausgabe**
- **Fehlertoleranz bei unvollständigen Daten**

## 💰 Kostenübersicht

OpenAI GPT-4o Preise (Stand 2024):
- Input: ~$2.50 pro 1M Tokens
- Output: ~$10.00 pro 1M Tokens

**Geschätzte Kosten pro PDF:**
- Kleine PDF (10 Seiten, 5 Produkte): ~$0.10 - $0.30
- Mittlere PDF (50 Seiten, 20 Produkte): ~$0.50 - $1.50
- Große PDF (100+ Seiten, 50+ Produkte): ~$2.00 - $5.00

**Kostenoptimierung:**
- ✅ "Nur-Text-Seiten überspringen" aktivieren
- ✅ Produktfilter verwenden
- ✅ Nur benötigte Felder auswählen
- ✅ Nur relevante Produkte auswählen

## 🔒 Datenschutz & Sicherheit

### Lokale Speicherung:
- ✅ API-Schlüssel nur lokal in `config.json`
- ✅ Keine Cloud-Synchronisation
- ✅ PDF-Daten werden nur temporär verarbeitet

### Datenübertragung:
- ✅ Nur Text wird an OpenAI gesendet
- ✅ Keine vollständigen PDF-Dateien
- ✅ HTTPS-verschlüsselte Verbindung
- ✅ Keine Speicherung bei OpenAI (gemäß deren Richtlinien)

## 🐛 Fehlerbehebung

### Problem: "Python ist nicht installiert"
**Lösung:**
1. Laden Sie Python von [python.org](https://www.python.org/downloads/) herunter
2. Bei der Installation: ✅ **"Add Python to PATH" aktivieren**
3. Starten Sie `start.bat` erneut

### Problem: "API-Schlüssel ungültig"
**Lösung:**
1. Überprüfen Sie den Schlüssel auf [platform.openai.com](https://platform.openai.com/api-keys)
2. Stellen Sie sicher, dass Sie Guthaben haben
3. Kopieren Sie den Schlüssel komplett (beginnt mit "sk-")

### Problem: "Keine Produkte gefunden"
**Lösung:**
1. Prüfen Sie ob die PDF Text enthält (keine reinen Bilder)
2. Versuchen Sie "Nur-Text-Seiten überspringen" zu deaktivieren
3. Stellen Sie sicher, dass die PDF Produktinformationen enthält

### Problem: "Extraktion dauert sehr lange"
**Lösung:**
1. Aktivieren Sie "Nur-Text-Seiten überspringen"
2. Wählen Sie weniger Produkte aus
3. Nutzen Sie Produktfilter
4. Wählen Sie nur wichtige Felder aus

### Problem: "Fehler beim Excel-Export"
**Lösung:**
1. Schließen Sie die Excel-Datei falls geöffnet
2. Wählen Sie einen anderen Speicherort
3. Prüfen Sie Schreibrechte im Zielordner

## 📊 Beispiel-Workflow

### Typischer Arbeitsablauf:

```
1. start.bat starten
   └─> Anwendung öffnet sich

2. API-Schlüssel eingeben und speichern
   └─> ✅ Bereit

3. PDF wählen und analysieren
   └─> 🔍 Analysiere PDF...
   └─> 📄 PDF geladen: 40 Seiten
   └─> 🤖 Identifiziere Produkte mit KI...
   └─> ✅ 25 Produkte gefunden

4. Produkte auswählen (z.B. alle Pelletöfen)
   └─> 5 Produkte ausgewählt

5. Beispiel anzeigen
   └─> 🔬 Erstelle Beispiel...
   └─> ✅ 12 Felder gefunden

6. Gewünschte Felder auswählen
   └─> 8 Felder ausgewählt

7. Daten extrahieren
   └─> 🔄 Extrahiere: Yulia
   └─> 🔄 Extrahiere: Piro2
   └─> ...
   └─> ✅ 15 Datensätze extrahiert

8. Nach Excel exportieren
   └─> 💾 Exportiere nach Excel...
   └─> ✅ Excel Datei gespeichert
   └─> 🎉 Fertig!
```

## 🔄 Updates & Wartung

### Anwendung aktualisieren:
```bash
# Virtuelle Umgebung aktivieren
venv\Scripts\activate

# Pakete aktualisieren
pip install --upgrade -r requirements.txt
```

### Neue Version installieren:
1. Laden Sie die neueste Version herunter
2. Ersetzen Sie die Dateien
3. Ihre `config.json` bleibt erhalten
4. Führen Sie `start.bat` aus

## 💡 Tipps & Tricks

### Tipp 1: Feldauswahl optimieren
- Zeigen Sie erst ein Beispiel an
- Wählen Sie nur wichtige Felder
- Fügen Sie benutzerdefinierte Felder hinzu

### Tipp 2: Mehrfach-Extraktion
- Extrahieren Sie verschiedene Produktgruppen separat
- Erstellen Sie mehrere Excel-Dateien nach Kategorie
- Nutzen Sie Filter für präzise Ergebnisse

### Tipp 3: Kosten sparen
- Testen Sie zuerst mit 1-2 Produkten
- Aktivieren Sie alle Filter-Optionen
- Wählen Sie nur benötigte Felder aus

### Tipp 4: Qualität verbessern
- Nutzen Sie hochwertige PDF-Dateien
- PDFs mit klarer Struktur funktionieren besser
- Deaktivieren Sie "Text-Seiten überspringen" für vollständige Extraktion

### Tipp 5: Batch-Verarbeitung
- Verarbeiten Sie ähnliche PDFs nacheinander
- Die Feldauswahl bleibt gespeichert
- Nutzen Sie konsistente Dateinamen

## 📞 Support & Hilfe

### Protokoll prüfen:
- Wechseln Sie zum Tab "📊 Status & Protokoll"
- Lesen Sie Fehlermeldungen
- Kopieren Sie relevante Informationen

### Häufige Fehlermeldungen:

**"RateLimitError"**
→ Zu viele Anfragen, warten Sie kurz und versuchen Sie es erneut

**"InvalidRequestError"**
→ API-Schlüssel prüfen oder OpenAI-Guthaben aufladen

**"FileNotFoundError"**
→ PDF-Pfad ist ungültig, wählen Sie die Datei erneut

**"JSONDecodeError"**
→ KI-Antwort konnte nicht verarbeitet werden, versuchen Sie es erneut

---

**Viel Erfolg mit Ihrer PDF-Extraktion! 🎉**
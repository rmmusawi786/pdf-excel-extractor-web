# 🚀 Schnellstart-Anleitung

## In 5 Minuten zur ersten Excel-Datei!

### Schritt 1: Start (30 Sekunden)
```
📁 Doppelklick auf: start.bat
```
Die Anwendung wird automatisch eingerichtet und gestartet.

### Schritt 2: API-Schlüssel (2 Minuten)

1. **OpenAI-Konto erstellen** (falls noch nicht vorhanden):
   - Gehen Sie zu: https://platform.openai.com/signup
   - Registrieren Sie sich
   
2. **API-Schlüssel erstellen**:
   - Gehen Sie zu: https://platform.openai.com/api-keys
   - Klicken Sie auf "Create new secret key"
   - Kopieren Sie den Schlüssel (beginnt mit `sk-...`)
   
3. **In der App eingeben**:
   - Fügen Sie den Schlüssel in das Feld "API Schlüssel" ein
   - Klicken Sie auf "💾 Speichern"

### Schritt 3: PDF laden (30 Sekunden)
```
1. Klick auf "📁 PDF wählen"
2. Wählen Sie Ihre PDF-Datei
3. Klick auf "🔍 Analysieren"
```

### Schritt 4: Produkte auswählen (30 Sekunden)
```
✅ Alle gefundenen Produkte werden angezeigt
   → Klicken Sie auf "✅ Alle auswählen"
   
   ODER
   
   → Wählen Sie einzelne Produkte aus (Mehrfachauswahl mit Strg+Klick)
```

### Schritt 5: Daten extrahieren (30 Sekunden)
```
1. Klick auf "🚀 Daten extrahieren"
2. Warten Sie auf die Bestätigung
```

### Schritt 6: Excel exportieren (30 Sekunden)
```
1. Klick auf "💾 Nach Excel exportieren"
2. Wählen Sie Speicherort und Dateiname
3. ✅ Fertig!
```

---

## 🎯 Erweiterte Nutzung (Optional)

### Felder auswählen (empfohlen für bessere Ergebnisse)

**Nach Schritt 4, vor Schritt 5:**

1. Klicken Sie auf "🔬 Beispiel anzeigen"
2. Die KI zeigt alle verfügbaren Felder an
3. Wechseln Sie zum Tab "📋 Feldauswahl"
4. Wählen Sie die gewünschten Felder aus
5. Fahren Sie fort mit Schritt 5

**Vorteile:**
- ✅ Schnellere Extraktion
- ✅ Geringere Kosten
- ✅ Nur relevante Daten

### Produktfilter verwenden

**Im Tab "⚙️ Optionen & Produkte":**

```
Artikelnummer: [z.B. 1067710]  → Nur diese Artikelnummer
Produktname:   [z.B. Yulia]     → Nur dieses Produkt
```

### Text-Seiten überspringen

```
☑ Nur-Text-Seiten überspringen
```
- ✅ Spart Zeit und API-Kosten
- ✅ Fokussiert auf Produktdaten

---

## 📊 Beispiel-Ergebnis

### Input: PDF-Preisliste
```
- 40 Seiten
- 25 verschiedene Produkte
- Deutsch/Englisch gemischt
```

### Output: Excel-Datei
```
Sheet 1: Pelletöfen (8 Produkte)
┌────────────┬──────────────┬────────┬──────────┐
│ Produktname│ Artikelnummer│ Preis €│ Leistung │
├────────────┼──────────────┼────────┼──────────┤
│ Yulia      │ 1067710      │ 190    │ 6,9 kW   │
│ Piro2      │ 8147301      │ 1.500  │ 6,9 kW   │
└────────────┴──────────────┴────────┴──────────┘

Sheet 2: Heizöfen (5 Produkte)
...

Sheet 3: Kamineinsätze (12 Produkte)
...
```

---

## ⚡ Tipps für optimale Ergebnisse

### 1. Erste Extraktion testen
```
✅ Wählen Sie 1-2 Produkte für ersten Test
✅ Überprüfen Sie das Ergebnis
✅ Passen Sie Feldauswahl an
✅ Dann alle Produkte extrahieren
```

### 2. Kosten optimieren
```
✅ "Nur-Text-Seiten überspringen" aktivieren
✅ Produktfilter verwenden
✅ Nur benötigte Felder auswählen
✅ Kleine Test-Extraktion zuerst
```

### 3. Qualität verbessern
```
✅ Hochwertige PDF-Dateien verwenden
✅ Felder vorher auswählen
✅ Filter präzise einstellen
✅ Benutzerdefinierte Felder für spezielle Daten
```

---

## 🐛 Häufige Probleme & Lösungen

### "Python ist nicht installiert"
```
→ Python von python.org installieren
→ Bei Installation "Add Python to PATH" aktivieren ✅
→ start.bat erneut ausführen
```

### "API-Schlüssel ungültig"
```
→ Schlüssel auf platform.openai.com überprüfen
→ Guthaben aufladen falls nötig
→ Schlüssel komplett kopieren (beginnt mit sk-)
```

### "Keine Produkte gefunden"
```
→ PDF enthält Text? (keine reinen Bilder)
→ "Nur-Text-Seiten überspringen" deaktivieren
→ Andere PDF-Datei testen
```

### "Extraktion dauert lange"
```
→ Normal bei großen PDFs (5-15 Min bei 100+ Seiten)
→ Optimierungen aktivieren (siehe Tipps)
→ Weniger Produkte/Felder auswählen
```

---

## 📞 Weitere Hilfe

- 📖 **Ausführliche Anleitung**: `ANLEITUNG.md`
- 📁 **Projekt-Details**: `PROJEKT_ÜBERSICHT.md`
- 🔧 **Installation testen**: `python test_installation.py`

---

## ✅ Checkliste vor dem Start

- [ ] Python 3.8+ installiert
- [ ] OpenAI API-Schlüssel vorhanden
- [ ] Internetverbindung aktiv
- [ ] PDF-Datei bereit
- [ ] `start.bat` ausgeführt
- [ ] API-Schlüssel gespeichert

**Wenn alle Punkte ✅ sind: Los geht's! 🚀**

---

**Geschätzte Zeit für erste Extraktion: 5-10 Minuten**  
**Geschätzte Kosten für Test-PDF: $0.10 - $0.50**
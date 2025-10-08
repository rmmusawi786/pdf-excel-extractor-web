# 📋 Änderungsprotokoll

## Version 1.1.0 - Dictionary-Flattening Update

### ✨ Neue Features

#### Automatisches Dictionary-Flattening
Die Anwendung flacht jetzt automatisch verschachtelte Dictionaries in separate Excel-Spalten auf.

**Problem (vorher):**
```
Excel-Spalte "technische_daten":
{'leistung_kW_h2o': '13,3', 'gesamtleistung_kW': '20', 'verbrauch_kg_h': '6,1'}
```

**Lösung (jetzt):**
```
Excel-Spalten:
- technische_daten_leistung_kW_h2o: 13,3
- technische_daten_gesamtleistung_kW: 20
- technische_daten_verbrauch_kg_h: 6,1
```

### 🔧 Technische Änderungen

#### 1. Neue `flatten_data()` Methode
- **Datei**: `app.py`, `app_enhanced.py`
- **Funktion**: Expandiert verschachtelte Dictionaries automatisch
- **Features**:
  - Erkennt Dictionary-Objekte
  - Erkennt Dictionary-Strings (z.B. "{'key': 'value'}")
  - Erstellt flache Struktur mit Präfix (z.B. `hauptfeld_unterfeld`)
  - Fehlertoleranz: Behält Original bei Parse-Fehlern

```python
def flatten_data(self, data_list):
    """Flacht verschachtelte Dictionaries in den Daten ab"""
    # Expandiert {'key1': 'val1', 'key2': 'val2'} 
    # zu separaten Spalten
```

#### 2. Verbesserte KI-Prompts
- **Datei**: `app_enhanced.py`
- **Änderung**: KI wird explizit angewiesen, flache JSON-Strukturen zu verwenden

**Neuer Prompt-Zusatz:**
```
WICHTIG: Verwende eine FLACHE JSON-Struktur!
- KEINE verschachtelten Objekte oder Dictionaries
- Jeder Wert sollte ein einfacher String oder Nummer sein
- Wenn mehrere zusammengehörige Werte existieren, benenne sie mit Präfix
```

**Beispiel im Prompt:**
```json
// RICHTIG:
{
  "masse_breite_cm": "46",
  "masse_tiefe_cm": "49",
  "masse_hoehe_cm": "97"
}

// FALSCH:
{
  "masse": {"breite": "46", "tiefe": "49", "hoehe": "97"}
}
```

#### 3. Erweiterte Excel-Export-Informationen
- Zeigt jetzt Anzahl der Spalten im Log an
- Bessere Übersicht über exportierte Daten

**Log-Ausgabe:**
```
✅ Sheet erstellt: Pelletöfen (15 Einträge, 24 Spalten)
```

### 📊 Vorher/Nachher Vergleich

#### Vorher:
| Produktname | technische_daten |
|-------------|------------------|
| Idro 70 | {'leistung_kW_h2o': '13,3', 'gesamtleistung_kW': '20', ...} |

#### Nachher:
| Produktname | technische_daten_leistung_kW_h2o | technische_daten_gesamtleistung_kW | technische_daten_verbrauch_kg_h |
|-------------|----------------------------------|-------------------------------------|--------------------------------|
| Idro 70 | 13,3 | 20 | 6,1 |

### 🎯 Betroffene Dateien

- ✅ `app.py` - Basis-Version aktualisiert
- ✅ `app_enhanced.py` - Erweiterte Version aktualisiert
- 📄 Beide Versionen haben identische Flattening-Logik

### 🔄 Abwärtskompatibilität

- ✅ Bestehende Funktionen unverändert
- ✅ Keine Breaking Changes
- ✅ Automatische Erkennung und Konvertierung
- ✅ Fallback auf Original bei Fehlern

### 📝 Verwendung

Keine Änderungen in der Bedienung erforderlich! Die Flattening-Funktion arbeitet automatisch:

1. PDF analysieren (wie gewohnt)
2. Produkte auswählen (wie gewohnt)
3. Daten extrahieren (wie gewohnt)
4. Excel exportieren → **Automatisches Flattening!**

### 🐛 Bekannte Einschränkungen

- Sehr tief verschachtelte Strukturen (>2 Ebenen) werden nur auf erster Ebene geflacht
- Bei Parse-Fehlern wird Originalwert beibehalten
- `eval()` wird für String-to-Dict Konvertierung verwendet (nur für vertrauenswürdige Daten)

### 🚀 Zukünftige Verbesserungen

Mögliche Erweiterungen:
- [ ] Rekursives Flattening für beliebig tiefe Strukturen
- [ ] Sichere JSON-Parsing statt `eval()`
- [ ] Benutzerdefinierte Separator für Feldnamen
- [ ] Option zum Deaktivieren von Flattening

---

**Version**: 1.1.0  
**Datum**: 8. Oktober 2024  
**Kategorie**: Feature-Update  
**Breaking Changes**: Keine
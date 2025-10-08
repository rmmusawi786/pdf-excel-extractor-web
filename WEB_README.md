# 🌐 PDF zu Excel Extraktor - Web Version

Eine cloudbasierte Webanwendung zur intelligenten Extraktion von Produktdaten aus PDF-Preislisten mit OpenAI GPT-4o.

![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0+-green.svg)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o-orange.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## ✨ Features

- 🚀 **Cloud-Ready**: Einfaches Deployment auf Heroku, Render, Vercel, Railway & mehr
- 🔐 **Sicher**: API-Schlüssel werden sicher in Sessions gespeichert
- 📱 **Responsive**: Modernes Web-Interface, funktioniert auf allen Geräten
- 🤖 **KI-gestützt**: Nutzt OpenAI GPT-4o für intelligente Datenextraktion
- 📊 **Excel-Export**: Automatischer Export in strukturierte Excel-Dateien
- 🎨 **Benutzerfreundlich**: Intuitive Oberfläche mit Echtzeit-Feedback

## 🚀 Schnellstart

### Lokal ausführen

```bash
# 1. Repository klonen
git clone <repository-url>
cd PDF

# 2. Abhängigkeiten installieren
pip install -r web_requirements.txt

# 3. Anwendung starten
python web_app.py
```

Öffnen Sie: `http://localhost:5000`

### Cloud-Deployment (1-Klick)

#### Render.com (Empfohlen - Kostenlos)
[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com)

1. Konto erstellen bei [Render.com](https://render.com)
2. "New Web Service" erstellen
3. Repository verbinden
4. `OPENAI_API_KEY` Umgebungsvariable setzen
5. Deploy!

#### Heroku
```bash
heroku create your-app-name
heroku config:set OPENAI_API_KEY=your_key
git push heroku main
```

#### Vercel
```bash
vercel
vercel env add OPENAI_API_KEY
vercel --prod
```

Weitere Optionen: Siehe [WEB_DEPLOYMENT_GUIDE.md](WEB_DEPLOYMENT_GUIDE.md)

## 📖 Verwendung

### 1. API-Schlüssel einrichten

**Option A: In der Web-Oberfläche (Empfohlen)**
- Öffnen Sie die Anwendung
- Geben Sie Ihren OpenAI API-Schlüssel ein
- Klicken Sie auf "Speichern"

**Option B: Umgebungsvariable (für Cloud)**
```bash
export OPENAI_API_KEY="sk-..."
```

### 2. PDF hochladen

1. Klicken Sie auf "PDF Datei wählen"
2. Wählen Sie Ihre Preisliste (max 50MB)
3. Klicken Sie auf "PDF Analysieren"

### 3. Produkte extrahieren

1. Warten Sie, bis die KI Produkte identifiziert
2. Wählen Sie gewünschte Produkte aus
3. Optional: Filter nach Artikelnummer oder Produktname
4. Klicken Sie auf "Daten extrahieren"

### 4. Excel exportieren

1. Klicken Sie auf "Nach Excel exportieren"
2. Die Datei wird automatisch heruntergeladen
3. Jedes Produkt erhält ein eigenes Sheet

## 🏗️ Projektstruktur

```
PDF/
├── web_app.py              # Flask-Hauptanwendung
├── templates/
│   └── index.html          # Web-Interface
├── web_requirements.txt    # Python-Abhängigkeiten
├── Procfile               # Heroku/Railway Konfiguration
├── runtime.txt            # Python-Version
├── render.yaml            # Render.com Konfiguration
├── vercel.json            # Vercel Konfiguration
├── .env.example           # Umgebungsvariablen-Template
├── WEB_DEPLOYMENT_GUIDE.md # Deployment-Anleitung
└── WEB_README.md          # Diese Datei
```

## 🔧 Konfiguration

### Umgebungsvariablen

Erstellen Sie eine `.env` Datei (lokal):

```env
OPENAI_API_KEY=sk-your-key-here
SECRET_KEY=your-secret-key
FLASK_ENV=production
PORT=5000
```

### Cloud-Konfiguration

Alle Cloud-Plattformen unterstützen Umgebungsvariablen:

- **Heroku**: `heroku config:set KEY=value`
- **Render**: Dashboard → Environment → Add Variable
- **Vercel**: `vercel env add KEY`
- **Railway**: Dashboard → Variables → New Variable

## 🛠️ API-Endpunkte

| Endpoint | Method | Beschreibung |
|----------|--------|--------------|
| `/` | GET | Hauptseite |
| `/api/save-api-key` | POST | API-Schlüssel speichern |
| `/api/upload-pdf` | POST | PDF hochladen |
| `/api/analyze-pdf` | POST | PDF analysieren |
| `/api/extract-data` | POST | Daten extrahieren |
| `/api/export-excel` | POST | Excel erstellen |
| `/api/download-excel` | GET | Excel herunterladen |
| `/api/clear-session` | POST | Session löschen |

## 🔐 Sicherheit

- ✅ API-Schlüssel werden sicher in Sessions gespeichert
- ✅ Datei-Upload-Validierung (nur PDF, max 50MB)
- ✅ Temporäre Dateien werden automatisch bereinigt
- ✅ Secrets Management via Umgebungsvariablen
- ✅ HTTPS in Produktion (automatisch durch Cloud-Provider)

## 📊 Unterstützte Cloud-Plattformen

| Platform | Kostenlos | Einfachheit | SSL | Empfehlung |
|----------|-----------|-------------|-----|------------|
| Render.com | ✅ | ⭐⭐⭐⭐⭐ | ✅ | 🏆 Beste Wahl |
| Railway.app | ✅* | ⭐⭐⭐⭐⭐ | ✅ | 🥈 Sehr gut |
| Vercel | ✅ | ⭐⭐⭐⭐ | ✅ | Serverless |
| Heroku | ✅* | ⭐⭐⭐⭐ | ✅ | Klassiker |
| Google Cloud Run | ✅* | ⭐⭐⭐ | ✅ | Enterprise |
| AWS Elastic Beanstalk | 🟡 | ⭐⭐ | ✅ | Enterprise |

*Begrenztes kostenloses Kontingent

## 💡 Unterschiede zur Desktop-Version

| Feature | Desktop (tkinter) | Web (Flask) |
|---------|-------------------|-------------|
| Installation | Nur Windows | Überall (Browser) |
| Deployment | Lokal | Cloud-fähig |
| UI | Native Windows | Responsive Web |
| API-Schlüssel | config.json | Session/Umgebung |
| Multi-User | ❌ | ✅ (mit Sessions) |
| Skalierbar | ❌ | ✅ |

## 🐛 Fehlerbehebung

### "Module not found"
```bash
pip install -r web_requirements.txt
```

### "API Key Invalid"
- Prüfen Sie den API-Schlüssel
- Stellen Sie sicher, dass Sie Guthaben haben
- Verwenden Sie `sk-proj-...` Format

### "File Upload Failed"
- Prüfen Sie Dateigröße (max 50MB)
- Verwenden Sie nur PDF-Dateien
- Prüfen Sie Netzwerkverbindung

### "500 Internal Server Error"
```bash
# Logs ansehen
heroku logs --tail  # Heroku
```

## 📈 Performance & Limits

### Empfohlene Einstellungen:

- **Worker**: 2-4 (für Cloud-Deployment)
- **Timeout**: 120s (für große PDFs)
- **Max File Size**: 50MB
- **Memory**: 512MB - 1GB

### API-Kosten (OpenAI):

- GPT-4o: ~$0.01-0.03 pro PDF (je nach Größe)
- Analyse: ~2-5 API-Calls pro PDF
- Extraktion: ~1-3 API-Calls pro Produkt

## 🤝 Beiträge

Beiträge sind willkommen! Bitte:

1. Fork das Repository
2. Erstellen Sie einen Feature-Branch
3. Commit Ihre Änderungen
4. Push zum Branch
5. Erstellen Sie einen Pull Request

## 📝 Lizenz

MIT License - siehe [LICENSE](LICENSE) für Details.

## 🆘 Support

- 📖 [Deployment-Guide](WEB_DEPLOYMENT_GUIDE.md)
- 🐛 [Issues](https://github.com/your-repo/issues)
- 💬 Discussions

## 🙏 Credits

- **OpenAI GPT-4o** für KI-Funktionen
- **Flask** für Web-Framework
- **PyMuPDF** für PDF-Verarbeitung
- **Pandas** für Excel-Export

## 🔄 Migration von Desktop zu Web

Haben Sie die Desktop-Version? So migrieren Sie:

1. Installieren Sie Web-Abhängigkeiten:
   ```bash
   pip install -r web_requirements.txt
   ```

2. Kopieren Sie Ihren API-Schlüssel:
   - Desktop: `config.json` → `api_key`
   - Web: Eingabe im Browser oder `.env`

3. Starten Sie die Web-Version:
   ```bash
   python web_app.py
   ```

4. Nutzen Sie die gleiche Funktionalität im Browser!

## 📱 Screenshots

### Hauptseite
- Moderne, responsive UI
- Drag & Drop PDF-Upload
- Echtzeit-Fortschrittsanzeige

### Produktauswahl
- Übersichtliche Produktliste
- Multi-Select mit Filtern
- Live-Vorschau

### Export
- Automatischer Excel-Download
- Separate Sheets pro Produkt
- Vollständige Datenextraktion

---

**Version**: 2.0.0 (Web)  
**Python**: 3.11+  
**Framework**: Flask 3.0+  
**KI**: OpenAI GPT-4o  

**Made with ❤️ for easy PDF data extraction**
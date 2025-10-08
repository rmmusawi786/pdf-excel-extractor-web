# 🌐 Web Deployment Guide - PDF zu Excel Extraktor

## 📋 Übersicht

Dies ist eine vollständige Anleitung zur Bereitstellung der Web-Version des PDF zu Excel Extraktors in der Cloud.

## 🚀 Schnellstart (Lokal testen)

### 1. Installation

```bash
# Abhängigkeiten installieren
pip install -r web_requirements.txt

# Umgebungsvariablen einrichten (optional)
cp .env.example .env
# Bearbeiten Sie .env und fügen Sie Ihren OpenAI API-Schlüssel hinzu
```

### 2. Anwendung starten

```bash
# Entwicklungsmodus
python web_app.py

# Produktionsmodus mit Gunicorn
gunicorn web_app:app --bind 0.0.0.0:5000
```

Die Anwendung ist dann verfügbar unter: `http://localhost:5000`

## ☁️ Cloud-Deployment-Optionen

### Option 1: Heroku (Empfohlen für Anfänger)

#### Schritte:

1. **Heroku CLI installieren**
   ```bash
   # Download von https://devcenter.heroku.com/articles/heroku-cli
   ```

2. **Login und App erstellen**
   ```bash
   heroku login
   heroku create pdf-excel-extractor-app
   ```

3. **Umgebungsvariablen setzen**
   ```bash
   heroku config:set SECRET_KEY=$(python -c 'import secrets; print(secrets.token_hex(16))')
   heroku config:set OPENAI_API_KEY=your_api_key_here
   ```

4. **Deployment**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git push heroku main
   ```

5. **App öffnen**
   ```bash
   heroku open
   ```

#### Erforderliche Dateien:
- ✅ `Procfile` (bereits vorhanden)
- ✅ `web_requirements.txt` (bereits vorhanden)
- ✅ `runtime.txt` (bereits vorhanden)

### Option 2: Render.com (Kostenlos & Einfach)

#### Schritte:

1. **Konto erstellen** bei [Render.com](https://render.com)

2. **Neuen Web Service erstellen**
   - Repository verbinden (GitHub/GitLab)
   - Oder Blueprint verwenden (`render.yaml`)

3. **Konfiguration** (wenn manuell):
   - Build Command: `pip install -r web_requirements.txt`
   - Start Command: `gunicorn web_app:app --bind 0.0.0.0:$PORT --timeout 120`

4. **Umgebungsvariablen** im Dashboard setzen:
   - `OPENAI_API_KEY` = Ihr API-Schlüssel
   - `SECRET_KEY` = (Auto-generiert)

5. **Deploy** - Render baut und startet automatisch!

#### Erforderliche Dateien:
- ✅ `render.yaml` (bereits vorhanden)
- ✅ `web_requirements.txt` (bereits vorhanden)

### Option 3: Vercel (Serverless)

#### Schritte:

1. **Vercel CLI installieren**
   ```bash
   npm install -g vercel
   ```

2. **Login**
   ```bash
   vercel login
   ```

3. **Deployment**
   ```bash
   vercel
   ```

4. **Umgebungsvariablen setzen** (im Dashboard oder CLI):
   ```bash
   vercel env add OPENAI_API_KEY
   vercel env add SECRET_KEY
   ```

5. **Produktionsdeployment**
   ```bash
   vercel --prod
   ```

#### Erforderliche Dateien:
- ✅ `vercel.json` (bereits vorhanden)
- ✅ `web_requirements.txt` (bereits vorhanden)

### Option 4: Railway.app

#### Schritte:

1. **Konto erstellen** bei [Railway.app](https://railway.app)

2. **Neues Projekt** -> "Deploy from GitHub"

3. **Umgebungsvariablen** hinzufügen:
   - `OPENAI_API_KEY`
   - `SECRET_KEY`

4. **Deploy** - Railway erkennt automatisch Python und startet!

#### Automatische Erkennung:
- Railway nutzt `Procfile` automatisch
- Oder `web_requirements.txt` für Installation

### Option 5: Google Cloud Run

#### Schritte:

1. **Dockerfile erstellen** (wird automatisch erkannt):
   ```dockerfile
   FROM python:3.11-slim
   WORKDIR /app
   COPY web_requirements.txt .
   RUN pip install -r web_requirements.txt
   COPY . .
   CMD exec gunicorn web_app:app --bind :$PORT --workers 1 --threads 8 --timeout 120
   ```

2. **Google Cloud SDK installieren**
   ```bash
   gcloud init
   ```

3. **Deployment**
   ```bash
   gcloud run deploy pdf-extractor \
     --source . \
     --platform managed \
     --region europe-west1 \
     --allow-unauthenticated \
     --set-env-vars OPENAI_API_KEY=your_key
   ```

### Option 6: AWS Elastic Beanstalk

#### Schritte:

1. **EB CLI installieren**
   ```bash
   pip install awsebcli
   ```

2. **Initialisieren**
   ```bash
   eb init -p python-3.11 pdf-extractor
   ```

3. **Umgebung erstellen**
   ```bash
   eb create pdf-extractor-env
   ```

4. **Umgebungsvariablen setzen**
   ```bash
   eb setenv OPENAI_API_KEY=your_key SECRET_KEY=your_secret
   ```

5. **Deployment**
   ```bash
   eb deploy
   ```

## 🔐 Sicherheitshinweise

### API-Schlüssel schützen

1. **NIE im Code speichern** - Immer Umgebungsvariablen verwenden
2. **In Web-Interface eingeben** - Nutzer können API-Schlüssel in der App eingeben
3. **Secrets Management** nutzen (GitHub Secrets, Heroku Config Vars, etc.)

### Empfohlene Einstellungen:

```python
# Bereits in web_app.py implementiert:
- Session-basierte API-Schlüsselspeicherung
- Sichere Datei-Uploads mit Validierung
- Temporäre Dateien mit automatischer Bereinigung
- HTTPS für Produktion (Cloud-Provider bieten dies)
```

## 📊 Ressourcen & Limits

### Heroku Free Tier:
- 550-1000 Dyno-Stunden/Monat
- 512 MB RAM
- Schläft nach 30 Min Inaktivität

### Render Free Tier:
- Unbegrenzte Stunden
- 512 MB RAM
- Schläft nach 15 Min Inaktivität

### Vercel Free Tier:
- 100 GB Bandwidth
- Serverless Functions
- Automatische SSL

### Railway Free Tier:
- $5 Startguthaben
- Sehr einfache Einrichtung

## 🛠️ Troubleshooting

### Problem: "Application Error"
**Lösung:**
```bash
# Logs ansehen
heroku logs --tail  # Heroku
render logs         # Render
vercel logs         # Vercel
```

### Problem: "Module not found"
**Lösung:**
- Prüfen Sie `web_requirements.txt`
- Stellen Sie sicher, dass alle Abhängigkeiten aufgeführt sind

### Problem: "API Key Invalid"
**Lösung:**
- Umgebungsvariable `OPENAI_API_KEY` setzen
- Oder API-Schlüssel in der Web-Oberfläche eingeben

### Problem: "File Upload Failed"
**Lösung:**
- Prüfen Sie Dateigröße (Max 50MB)
- Stellen Sie sicher, dass Temp-Verzeichnis beschreibbar ist

## 🎯 Produktions-Checkliste

- [ ] Umgebungsvariablen gesetzt (`OPENAI_API_KEY`, `SECRET_KEY`)
- [ ] `FLASK_ENV=production` gesetzt
- [ ] HTTPS aktiviert (meist automatisch durch Cloud-Provider)
- [ ] Error-Logging konfiguriert
- [ ] Datei-Upload-Limits geprüft
- [ ] Backup-Strategie für Daten (falls persistent)

## 📱 Multi-Cloud-Deployment

Sie können die App auf mehreren Plattformen gleichzeitig deployen:

```bash
# Heroku
git push heroku main

# Render
# Über Dashboard oder render.yaml

# Vercel
vercel --prod

# Railway
# Über GitHub-Integration
```

## 🆘 Support & Kontakt

- **Logs prüfen:** Alle Plattformen bieten Log-Ansicht
- **Dokumentation:** Jede Plattform hat ausführliche Docs
- **Community:** Stack Overflow, Discord-Server der Plattformen

## 📄 Wichtige Dateien

| Datei | Zweck | Platform |
|-------|-------|----------|
| `web_app.py` | Hauptanwendung | Alle |
| `web_requirements.txt` | Python-Abhängigkeiten | Alle |
| `Procfile` | Start-Command | Heroku, Railway |
| `runtime.txt` | Python-Version | Heroku |
| `render.yaml` | Render-Konfiguration | Render |
| `vercel.json` | Vercel-Konfiguration | Vercel |
| `.env.example` | Umgebungsvariablen-Template | Lokal |
| `templates/index.html` | Web-Interface | Alle |

## 🚀 Empfehlung

**Für Einsteiger:** Render.com oder Railway.app
- Kostenlos
- Einfache Einrichtung
- Automatische SSL
- Gute Performance

**Für Profis:** Google Cloud Run oder AWS
- Mehr Kontrolle
- Bessere Skalierung
- Enterprise-Features

**Für Prototypen:** Vercel
- Sehr schnell
- Serverless
- Ideal für Tests

---

**Version:** 1.0.0  
**Letztes Update:** 2025  
**Kompatibilität:** Python 3.11+
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext, simpledialog
import json
import os
from pathlib import Path
import threading
from typing import List, Dict, Optional
import fitz  # PyMuPDF
from openai import OpenAI
import pandas as pd
from dataclasses import dataclass
import re

@dataclass
class ProductData:
    """Produktdaten-Struktur"""
    page_number: int
    product_name: str
    article_number: str
    raw_text: str
    extracted_data: Dict

class PDFExtractorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("PDF zu Excel Extraktor mit KI")
        self.root.geometry("1200x800")
        
        # Konfiguration laden
        self.config_file = "config.json"
        self.config = self.load_config()
        
        # OpenAI Client
        self.openai_client = None
        
        # Daten
        self.pdf_path = None
        self.extracted_products = []
        self.pdf_text_by_page = {}
        self.sample_fields = []
        self.selected_fields = []
        
        self.setup_ui()
        
    def load_config(self) -> Dict:
        """Konfiguration laden"""
        if os.path.exists(self.config_file):
            with open(self.config_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {"api_key": "", "last_pdf": ""}
    
    def save_config(self):
        """Konfiguration speichern"""
        with open(self.config_file, 'w', encoding='utf-8') as f:
            json.dump(self.config, f, indent=2)
    
    def setup_ui(self):
        """GUI erstellen"""
        # Header Frame
        header_frame = ttk.Frame(self.root, padding="10")
        header_frame.pack(fill=tk.X)
        
        ttk.Label(header_frame, text="PDF zu Excel Extraktor mit KI", 
                 font=('Arial', 18, 'bold'), foreground='#2c3e50').pack()
        ttk.Label(header_frame, text="Intelligente Produktdaten-Extraktion aus PDF-Preislisten", 
                 font=('Arial', 10), foreground='#7f8c8d').pack()
        
        # API Key Frame
        api_frame = ttk.LabelFrame(self.root, text="🔑 OpenAI API Einstellungen", padding="10")
        api_frame.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Label(api_frame, text="API Schlüssel:").pack(side=tk.LEFT, padx=5)
        self.api_key_entry = ttk.Entry(api_frame, width=50, show="*")
        self.api_key_entry.pack(side=tk.LEFT, padx=5)
        self.api_key_entry.insert(0, self.config.get("api_key", ""))
        
        ttk.Button(api_frame, text="💾 Speichern", 
                  command=self.save_api_key).pack(side=tk.LEFT, padx=5)
        ttk.Button(api_frame, text="👁 Anzeigen", 
                  command=self.toggle_api_key).pack(side=tk.LEFT)
        
        # PDF Auswahl Frame
        pdf_frame = ttk.LabelFrame(self.root, text="📄 PDF Datei", padding="10")
        pdf_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.pdf_path_var = tk.StringVar(value=self.config.get("last_pdf", ""))
        ttk.Entry(pdf_frame, textvariable=self.pdf_path_var, 
                 state='readonly', width=80).pack(side=tk.LEFT, padx=5)
        ttk.Button(pdf_frame, text="📁 PDF wählen", 
                  command=self.select_pdf).pack(side=tk.LEFT, padx=5)
        ttk.Button(pdf_frame, text="🔍 Analysieren", 
                  command=self.analyze_pdf).pack(side=tk.LEFT)
        
        # Notebook für Tabs
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Tab 1: Optionen und Produkte
        tab1 = ttk.Frame(self.notebook)
        self.notebook.add(tab1, text="⚙️ Optionen & Produkte")
        
        # Optionen Frame
        options_frame = ttk.LabelFrame(tab1, text="Extraktionsoptionen", padding="10")
        options_frame.pack(fill=tk.X, padx=5, pady=5)
        
        # Textseiten überspringen
        self.skip_text_pages_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(options_frame, text="📝 Nur-Text-Seiten überspringen (spart Zeit und Kosten)", 
                       variable=self.skip_text_pages_var).pack(anchor=tk.W)
        
        # Produktfilter Frame
        filter_frame = ttk.Frame(options_frame)
        filter_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(filter_frame, text="🔎 Produktfilter (optional):").pack(side=tk.LEFT, padx=5)
        
        ttk.Label(filter_frame, text="Artikelnummer:").pack(side=tk.LEFT, padx=5)
        self.article_filter_entry = ttk.Entry(filter_frame, width=20)
        self.article_filter_entry.pack(side=tk.LEFT, padx=5)
        
        ttk.Label(filter_frame, text="Produktname:").pack(side=tk.LEFT, padx=5)
        self.product_filter_entry = ttk.Entry(filter_frame, width=20)
        self.product_filter_entry.pack(side=tk.LEFT, padx=5)
        
        # Gefundene Produkte Frame
        products_frame = ttk.LabelFrame(tab1, text="📦 Gefundene Produkte", padding="10")
        products_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Produkte Listbox mit Scrollbar
        list_frame = ttk.Frame(products_frame)
        list_frame.pack(fill=tk.BOTH, expand=True)
        
        scrollbar = ttk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.products_listbox = tk.Listbox(list_frame, yscrollcommand=scrollbar.set, 
                                          selectmode=tk.MULTIPLE, height=10, font=('Arial', 10))
        self.products_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.products_listbox.yview)
        
        # Buttons Frame
        buttons_frame = ttk.Frame(products_frame)
        buttons_frame.pack(fill=tk.X, pady=5)
        
        ttk.Button(buttons_frame, text="✅ Alle auswählen", 
                  command=self.select_all_products).pack(side=tk.LEFT, padx=5)
        ttk.Button(buttons_frame, text="❌ Auswahl aufheben", 
                  command=self.deselect_all_products).pack(side=tk.LEFT, padx=5)
        ttk.Button(buttons_frame, text="🔬 Beispiel anzeigen", 
                  command=self.show_sample).pack(side=tk.LEFT, padx=5)
        
        # Tab 2: Feldauswahl
        tab2 = ttk.Frame(self.notebook)
        self.notebook.add(tab2, text="📋 Feldauswahl")
        
        fields_info = ttk.Label(tab2, text="Wählen Sie die zu extrahierenden Felder aus:", 
                               font=('Arial', 11, 'bold'))
        fields_info.pack(pady=10)
        
        # Felder Listbox
        fields_list_frame = ttk.Frame(tab2)
        fields_list_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        fields_scrollbar = ttk.Scrollbar(fields_list_frame)
        fields_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.fields_listbox = tk.Listbox(fields_list_frame, yscrollcommand=fields_scrollbar.set,
                                        selectmode=tk.MULTIPLE, font=('Arial', 10))
        self.fields_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        fields_scrollbar.config(command=self.fields_listbox.yview)
        
        # Feld Buttons
        fields_buttons = ttk.Frame(tab2)
        fields_buttons.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Button(fields_buttons, text="✅ Alle Felder auswählen", 
                  command=self.select_all_fields).pack(side=tk.LEFT, padx=5)
        ttk.Button(fields_buttons, text="❌ Auswahl aufheben", 
                  command=self.deselect_all_fields).pack(side=tk.LEFT, padx=5)
        ttk.Button(fields_buttons, text="➕ Benutzerdefiniertes Feld", 
                  command=self.add_custom_field).pack(side=tk.LEFT, padx=5)
        
        # Tab 3: Log
        tab3 = ttk.Frame(self.notebook)
        self.notebook.add(tab3, text="📊 Status & Protokoll")
        
        self.log_text = scrolledtext.ScrolledText(tab3, height=20, wrap=tk.WORD, font=('Consolas', 9))
        self.log_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Aktions Frame
        action_frame = ttk.Frame(self.root, padding="10")
        action_frame.pack(fill=tk.X)
        
        self.extract_button = ttk.Button(action_frame, text="🚀 Daten extrahieren", 
                                         command=self.extract_data, state=tk.DISABLED)
        self.extract_button.pack(side=tk.LEFT, padx=5)
        
        self.export_button = ttk.Button(action_frame, text="💾 Nach Excel exportieren", 
                                        command=self.export_to_excel, state=tk.DISABLED)
        self.export_button.pack(side=tk.LEFT, padx=5)
        
        # Progress Bar
        self.progress = ttk.Progressbar(action_frame, mode='indeterminate')
        self.progress.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        
        # Status Label
        self.status_var = tk.StringVar(value="Bereit")
        status_label = ttk.Label(action_frame, textvariable=self.status_var, 
                                font=('Arial', 10), foreground='#27ae60')
        status_label.pack(side=tk.RIGHT, padx=10)
    
    def log(self, message: str):
        """Nachricht ins Log schreiben"""
        self.log_text.insert(tk.END, f"{message}\n")
        self.log_text.see(tk.END)
        self.root.update()
    
    def save_api_key(self):
        """API Schlüssel speichern"""
        api_key = self.api_key_entry.get().strip()
        if api_key:
            self.config["api_key"] = api_key
            self.save_config()
            self.openai_client = OpenAI(api_key=api_key)
            messagebox.showinfo("Erfolg", "API Schlüssel gespeichert!")
            self.log("✅ API Schlüssel gespeichert")
        else:
            messagebox.showwarning("Warnung", "Bitte geben Sie einen API Schlüssel ein")
    
    def toggle_api_key(self):
        """API Schlüssel anzeigen/verbergen"""
        if self.api_key_entry.cget('show') == '*':
            self.api_key_entry.config(show='')
        else:
            self.api_key_entry.config(show='*')
    
    def select_pdf(self):
        """PDF Datei auswählen"""
        filename = filedialog.askopenfilename(
            title="PDF Datei wählen",
            filetypes=[("PDF Dateien", "*.pdf"), ("Alle Dateien", "*.*")]
        )
        if filename:
            self.pdf_path = filename
            self.pdf_path_var.set(filename)
            self.config["last_pdf"] = filename
            self.save_config()
            self.log(f"✅ PDF ausgewählt: {Path(filename).name}")
    
    def analyze_pdf(self):
        """PDF analysieren und Produkte finden"""
        if not self.pdf_path:
            messagebox.showwarning("Warnung", "Bitte wählen Sie zuerst eine PDF Datei")
            return
        
        if not self.config.get("api_key"):
            messagebox.showwarning("Warnung", "Bitte geben Sie einen API Schlüssel ein")
            return
        
        self.status_var.set("Analysiere PDF...")
        self.progress.start()
        self.log("🔍 Starte PDF-Analyse...")
        
        thread = threading.Thread(target=self._analyze_pdf_thread)
        thread.daemon = True
        thread.start()
    
    def _analyze_pdf_thread(self):
        """PDF Analyse im Thread"""
        try:
            # PDF öffnen
            doc = fitz.open(self.pdf_path)
            self.log(f"📄 PDF geladen: {len(doc)} Seiten")
            
            # Text extrahieren mit erweiterten Optionen
            self.pdf_text_by_page = {}
            for page_num in range(len(doc)):
                page = doc[page_num]
                
                # Text extrahieren
                text = page.get_text()
                
                # Prüfe ob Seite Tabellen enthält
                tables = page.find_tables()
                has_tables = len(tables.tables) > 0 if tables else False
                
                # Prüfe ob Seite Bilder enthält
                images = page.get_images()
                has_images = len(images) > 0
                
                self.pdf_text_by_page[page_num] = {
                    'text': text,
                    'has_tables': has_tables,
                    'has_images': has_images,
                    'is_text_only': not (has_tables or has_images) and len(text.strip()) > 100
                }
            
            doc.close()
            
            # Produkte identifizieren mit OpenAI
            self.log("🤖 Identifiziere Produkte mit KI...")
            self._identify_products()
            
            self.root.after(0, self._analysis_complete)
            
        except Exception as e:
            self.root.after(0, lambda: self.log(f"❌ Fehler: {str(e)}"))
            self.root.after(0, lambda: messagebox.showerror("Fehler", str(e)))
        finally:
            self.root.after(0, self.progress.stop)
            self.root.after(0, lambda: self.status_var.set("Bereit"))
    
    def _identify_products(self):
        """Produkte mit OpenAI identifizieren"""
        if not self.openai_client:
            self.openai_client = OpenAI(api_key=self.config.get("api_key"))
        
        # Ersten paar Seiten mit Produktdaten analysieren
        sample_pages = []
        for page_num, page_data in list(self.pdf_text_by_page.items())[:10]:
            if self.skip_text_pages_var.get() and page_data['is_text_only']:
                continue
            sample_pages.append(page_data['text'])
        
        sample_text = "\n\n---PAGE BREAK---\n\n".join(sample_pages[:5])
        
        prompt = f"""Analysiere diesen PDF-Text aus einer Preisliste und identifiziere alle Produkte.

Textauszug:
{sample_text[:6000]}

Aufgaben:
1. Finde alle Produktnamen (z.B. Yulia, Piro2, Dida Idro, Kubicalor, Layma2, etc.)
2. Finde die zugehörigen Artikelnummern/Codes falls vorhanden
3. Erkenne die Produktkategorien (z.B. Pelletöfen, Holzöfen, etc.)

Antworte im JSON Format:
{{
  "products": [
    {{
      "name": "Produktname",
      "category": "Kategorie",
      "article_numbers": ["code1", "code2"]
    }},
    ...
  ]
}}
"""
        
        try:
            response = self.openai_client.chat.completions.create(
                model="gpt-4o",
                messages=[{"role": "user", "content": prompt}],
                response_format={"type": "json_object"}
            )
            
            result = json.loads(response.choices[0].message.content)
            products = result.get("products", [])
            
            # Produkte in der Liste anzeigen
            self.products_listbox.delete(0, tk.END)
            for product in products:
                product_name = product.get("name", "Unknown")
                category = product.get("category", "")
                display_text = f"{product_name}"
                if category:
                    display_text += f" ({category})"
                self.products_listbox.insert(tk.END, display_text)
            
            self.extracted_products = products
            self.log(f"✅ {len(products)} Produkte gefunden")
            
        except Exception as e:
            self.log(f"❌ KI-Fehler: {str(e)}")
    
    def _analysis_complete(self):
        """Analyse abgeschlossen"""
        self.extract_button.config(state=tk.NORMAL)
        self.status_var.set("Analyse abgeschlossen")
        self.log("✅ Analyse abgeschlossen - Wählen Sie Produkte aus")
        messagebox.showinfo("Erfolg", "PDF Analyse abgeschlossen!\n\nWählen Sie nun die zu extrahierenden Produkte aus.")
    
    def select_all_products(self):
        """Alle Produkte auswählen"""
        self.products_listbox.select_set(0, tk.END)
    
    def deselect_all_products(self):
        """Alle Produkte abwählen"""
        self.products_listbox.select_clear(0, tk.END)
    
    def show_sample(self):
        """Beispieldaten anzeigen"""
        selected_indices = self.products_listbox.curselection()
        if not selected_indices:
            messagebox.showwarning("Warnung", "Bitte wählen Sie mindestens ein Produkt")
            return
        
        self.status_var.set("Erstelle Beispiel...")
        self.progress.start()
        
        thread = threading.Thread(target=self._show_sample_thread, args=(selected_indices[0],))
        thread.daemon = True
        thread.start()
    
    def _show_sample_thread(self, product_index):
        """Beispiel im Thread erstellen"""
        try:
            product = self.extracted_products[product_index]
            product_name = product.get("name", "")
            
            # Finde erste relevante Seite
            for page_num, page_data in self.pdf_text_by_page.items():
                if product_name.lower() in page_data['text'].lower():
                    page_text = page_data['text']
                    
                    # Extrahiere Beispieldaten
                    prompt = f"""Extrahiere ALLE verfügbaren Datenfelder für das Produkt "{product_name}" aus diesem Text.

Text:
{page_text[:3000]}

Liste alle Datenfelder auf, die du finden kannst (z.B. Produktname, Artikelnummer, Preis, kW, Maße, Gewicht, Farben, etc.)

WICHTIG: Verwende FLACHE Struktur - keine verschachtelten Objekte!
Jedes Feld sollte direkt im Hauptobjekt sein, nicht in Unter-Objekten.

Antworte im JSON Format:
{{
  "sample_data": {{
    "feldname1": "wert1",
    "feldname2": "wert2",
    "technische_daten_kw": "6,9",
    "masse_breite_cm": "46",
    ...
  }},
  "available_fields": ["feldname1", "feldname2", ...]
}}
"""
                    
                    response = self.openai_client.chat.completions.create(
                        model="gpt-4o",
                        messages=[{"role": "user", "content": prompt}],
                        response_format={"type": "json_object"}
                    )
                    
                    result = json.loads(response.choices[0].message.content)
                    self.sample_fields = result.get("available_fields", [])
                    sample_data = result.get("sample_data", {})
                    
                    # Felder in Listbox anzeigen
                    self.root.after(0, self._update_fields_list, sample_data)
                    break
            
        except Exception as e:
            self.root.after(0, lambda: self.log(f"❌ Fehler beim Beispiel: {str(e)}"))
        finally:
            self.root.after(0, self.progress.stop)
            self.root.after(0, lambda: self.status_var.set("Bereit"))
    
    def _update_fields_list(self, sample_data):
        """Feldliste aktualisieren"""
        self.fields_listbox.delete(0, tk.END)
        for field, value in sample_data.items():
            display_text = f"{field}: {value}"
            self.fields_listbox.insert(tk.END, display_text)
        
        # Alle standardmäßig auswählen
        self.fields_listbox.select_set(0, tk.END)
        
        # Zu Feldauswahl-Tab wechseln
        self.notebook.select(1)
        self.log(f"✅ {len(sample_data)} Felder gefunden - Wählen Sie die gewünschten aus")
        messagebox.showinfo("Beispiel", f"Es wurden {len(sample_data)} Datenfelder gefunden.\n\nWählen Sie die zu extrahierenden Felder aus.")
    
    def select_all_fields(self):
        """Alle Felder auswählen"""
        self.fields_listbox.select_set(0, tk.END)
    
    def deselect_all_fields(self):
        """Alle Felder abwählen"""
        self.fields_listbox.select_clear(0, tk.END)
    
    def add_custom_field(self):
        """Benutzerdefiniertes Feld hinzufügen"""
        field_name = tk.simpledialog.askstring("Benutzerdefiniertes Feld", 
                                               "Geben Sie den Feldnamen ein:")
        if field_name:
            self.fields_listbox.insert(tk.END, f"{field_name}: (benutzerdefiniert)")
            self.log(f"✅ Benutzerdefiniertes Feld hinzugefügt: {field_name}")
    
    def extract_data(self):
        """Daten extrahieren"""
        selected_indices = self.products_listbox.curselection()
        if not selected_indices:
            messagebox.showwarning("Warnung", "Bitte wählen Sie mindestens ein Produkt")
            return
        
        # Ausgewählte Felder holen
        field_indices = self.fields_listbox.curselection()
        if field_indices:
            self.selected_fields = []
            for idx in field_indices:
                field_text = self.fields_listbox.get(idx)
                field_name = field_text.split(':')[0].strip()
                self.selected_fields.append(field_name)
        
        self.status_var.set("Extrahiere Daten...")
        self.progress.start()
        self.log("📊 Starte Datenextraktion...")
        
        thread = threading.Thread(target=self._extract_data_thread, args=(selected_indices,))
        thread.daemon = True
        thread.start()
    
    def _extract_data_thread(self, selected_indices):
        """Daten Extraktion im Thread"""
        try:
            selected_products = [self.extracted_products[i] for i in selected_indices]
            
            # Filter anwenden
            article_filter = self.article_filter_entry.get().strip()
            product_filter = self.product_filter_entry.get().strip()
            
            all_extracted_data = []
            
            for product in selected_products:
                product_name = product.get("name", "")
                
                # Filter prüfen
                if product_filter and product_filter.lower() not in product_name.lower():
                    continue
                
                self.root.after(0, lambda pn=product_name: self.log(f"🔄 Extrahiere: {pn}"))
                
                # Relevante Seiten finden
                relevant_pages = []
                for page_num, page_data in self.pdf_text_by_page.items():
                    # Überspringe Text-Only Seiten wenn aktiviert
                    if self.skip_text_pages_var.get() and page_data['is_text_only']:
                        continue
                    
                    if product_name.lower() in page_data['text'].lower():
                        relevant_pages.append(page_num)
                
                # Daten mit OpenAI extrahieren
                for page_num in relevant_pages[:3]:  # Max 3 Seiten pro Produkt
                    page_text = self.pdf_text_by_page[page_num]['text']
                    
                    # Feldliste für Prompt
                    if self.selected_fields:
                        fields_str = ", ".join(self.selected_fields)
                        field_instruction = f"Extrahiere speziell diese Felder: {fields_str}"
                    else:
                        field_instruction = "Extrahiere alle verfügbaren Informationen"
                    
                    extraction_prompt = f"""Extrahiere Produktinformationen für "{product_name}" aus diesem Text.

Text:
{page_text}

Aufgabe: {field_instruction}

Zusätzlich extrahiere falls vorhanden:
- Produktname
- Artikelnummer/Code
- Preis (€)
- Technische Daten (kW, Maße, Gewicht, etc.)
- Farben/Varianten
- Kategorie

WICHTIG: Verwende eine FLACHE JSON-Struktur!
- KEINE verschachtelten Objekte oder Dictionaries
- Jeder Wert sollte ein einfacher String oder Nummer sein
- Wenn mehrere zusammengehörige Werte existieren, benenne sie mit Präfix (z.B. "masse_breite", "masse_tiefe", "masse_hoehe")

Beispiel RICHTIG:
{{
  "produktname": "Yulia",
  "artikelnummer": "1067710",
  "preis_euro": "190",
  "leistung_kw": "6,9",
  "masse_breite_cm": "46",
  "masse_tiefe_cm": "49",
  "masse_hoehe_cm": "97"
}}

Beispiel FALSCH (verschachtelt):
{{
  "masse": {{"breite": "46", "tiefe": "49"}}
}}

Antworte im JSON Format mit allen gefundenen Daten:
{{
  "produktname": "...",
  "artikelnummer": "...",
  ...
}}
"""
                    
                    response = self.openai_client.chat.completions.create(
                        model="gpt-4o",
                        messages=[{"role": "user", "content": extraction_prompt}],
                        response_format={"type": "json_object"}
                    )
                    
                    data = json.loads(response.choices[0].message.content)
                    data["_seite"] = page_num + 1
                    data["_produkt"] = product_name
                    data["_kategorie"] = product.get("category", "")
                    
                    # Artikelnummer Filter
                    if article_filter:
                        article_num = data.get("artikelnummer", "")
                        if article_filter.lower() not in str(article_num).lower():
                            continue
                    
                    all_extracted_data.append(data)
            
            self.all_extracted_data = all_extracted_data
            self.root.after(0, self._extraction_complete)
            
        except Exception as e:
            self.root.after(0, lambda: self.log(f"❌ Fehler: {str(e)}"))
            self.root.after(0, lambda: messagebox.showerror("Fehler", str(e)))
        finally:
            self.root.after(0, self.progress.stop)
            self.root.after(0, lambda: self.status_var.set("Bereit"))
    
    def _extraction_complete(self):
        """Extraktion abgeschlossen"""
        self.export_button.config(state=tk.NORMAL)
        self.notebook.select(2)  # Zu Log-Tab wechseln
        self.log(f"✅ {len(self.all_extracted_data)} Datensätze erfolgreich extrahiert")
        messagebox.showinfo("Erfolg", f"{len(self.all_extracted_data)} Datensätze erfolgreich extrahiert!\n\nKlicken Sie auf 'Nach Excel exportieren'.")
    
    def flatten_data(self, data_list):
        """Flacht verschachtelte Dictionaries in den Daten ab"""
        flattened_list = []
        
        for item in data_list:
            flattened_item = {}
            
            for key, value in item.items():
                # Prüfe ob Wert ein Dictionary ist oder ein String der wie ein Dict aussieht
                if isinstance(value, dict):
                    # Dictionary direkt expandieren
                    for sub_key, sub_value in value.items():
                        flattened_item[f"{key}_{sub_key}"] = sub_value
                elif isinstance(value, str) and value.strip().startswith('{') and value.strip().endswith('}'):
                    # Versuche String als Dictionary zu parsen
                    try:
                        parsed_dict = eval(value)  # Vorsichtig: nur für vertrauenswürdige Daten
                        if isinstance(parsed_dict, dict):
                            for sub_key, sub_value in parsed_dict.items():
                                flattened_item[f"{key}_{sub_key}"] = sub_value
                        else:
                            flattened_item[key] = value
                    except:
                        # Wenn Parsing fehlschlägt, behalte Original
                        flattened_item[key] = value
                else:
                    # Normaler Wert
                    flattened_item[key] = value
            
            flattened_list.append(flattened_item)
        
        return flattened_list
    
    def export_to_excel(self):
        """Nach Excel exportieren"""
        if not hasattr(self, 'all_extracted_data') or not self.all_extracted_data:
            messagebox.showwarning("Warnung", "Keine Daten zum Exportieren")
            return
        
        # Dateiname wählen
        filename = filedialog.asksaveasfilename(
            title="Excel Datei speichern",
            defaultextension=".xlsx",
            filetypes=[("Excel Dateien", "*.xlsx"), ("Alle Dateien", "*.*")]
        )
        
        if not filename:
            return
        
        try:
            self.status_var.set("Exportiere nach Excel...")
            self.log("💾 Exportiere nach Excel...")
            
            # Daten nach Kategorie/Produkt gruppieren
            grouped_data = {}
            for data in self.all_extracted_data:
                category = data.get("_kategorie", "Sonstige")
                if not category:
                    category = data.get("_produkt", "Sonstige")
                
                if category not in grouped_data:
                    grouped_data[category] = []
                grouped_data[category].append(data)
            
            # Excel Writer erstellen
            with pd.ExcelWriter(filename, engine='openpyxl') as writer:
                for category, items in grouped_data.items():
                    # Daten flach machen (verschachtelte Dictionaries expandieren)
                    flattened_items = self.flatten_data(items)
                    
                    # DataFrame erstellen
                    df = pd.DataFrame(flattened_items)
                    
                    # Sheet Name (max 31 Zeichen, keine ungültigen Zeichen)
                    sheet_name = category[:31].replace('/', '-').replace('\\', '-')
                    df.to_excel(writer, sheet_name=sheet_name, index=False)
                    
                    self.log(f"✅ Sheet erstellt: {sheet_name} ({len(items)} Einträge, {len(df.columns)} Spalten)")
            
            self.status_var.set("Export abgeschlossen")
            self.log(f"✅ Excel Datei gespeichert: {filename}")
            messagebox.showinfo("Erfolg", f"Daten erfolgreich exportiert!\n\n{filename}")
            
        except Exception as e:
            self.log(f"❌ Export-Fehler: {str(e)}")
            messagebox.showerror("Fehler", f"Export fehlgeschlagen:\n{str(e)}")

def main():
    root = tk.Tk()
    app = PDFExtractorApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
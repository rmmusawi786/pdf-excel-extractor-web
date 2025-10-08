import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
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
        self.root.title("PDF zu Excel Extraktor")
        self.root.geometry("1000x700")
        
        # Konfiguration laden
        self.config_file = "config.json"
        self.config = self.load_config()
        
        # OpenAI Client
        self.openai_client = None
        
        # Daten
        self.pdf_path = None
        self.extracted_products = []
        self.pdf_text_by_page = {}
        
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
                 font=('Arial', 16, 'bold')).pack()
        
        # API Key Frame
        api_frame = ttk.LabelFrame(self.root, text="OpenAI API Einstellungen", padding="10")
        api_frame.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Label(api_frame, text="API Schlüssel:").pack(side=tk.LEFT, padx=5)
        self.api_key_entry = ttk.Entry(api_frame, width=50, show="*")
        self.api_key_entry.pack(side=tk.LEFT, padx=5)
        self.api_key_entry.insert(0, self.config.get("api_key", ""))
        
        ttk.Button(api_frame, text="Speichern", 
                  command=self.save_api_key).pack(side=tk.LEFT, padx=5)
        ttk.Button(api_frame, text="Anzeigen", 
                  command=self.toggle_api_key).pack(side=tk.LEFT)
        
        # PDF Auswahl Frame
        pdf_frame = ttk.LabelFrame(self.root, text="PDF Datei", padding="10")
        pdf_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.pdf_path_var = tk.StringVar(value=self.config.get("last_pdf", ""))
        ttk.Entry(pdf_frame, textvariable=self.pdf_path_var, 
                 state='readonly', width=70).pack(side=tk.LEFT, padx=5)
        ttk.Button(pdf_frame, text="PDF wählen", 
                  command=self.select_pdf).pack(side=tk.LEFT, padx=5)
        ttk.Button(pdf_frame, text="Analysieren", 
                  command=self.analyze_pdf).pack(side=tk.LEFT)
        
        # Optionen Frame
        options_frame = ttk.LabelFrame(self.root, text="Extraktionsoptionen", padding="10")
        options_frame.pack(fill=tk.X, padx=10, pady=5)
        
        # Textseiten überspringen
        self.skip_text_pages_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(options_frame, text="Nur-Text-Seiten überspringen", 
                       variable=self.skip_text_pages_var).pack(anchor=tk.W)
        
        # Produktfilter Frame
        filter_frame = ttk.Frame(options_frame)
        filter_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(filter_frame, text="Produktfilter (optional):").pack(side=tk.LEFT, padx=5)
        
        ttk.Label(filter_frame, text="Artikelnummer:").pack(side=tk.LEFT, padx=5)
        self.article_filter_entry = ttk.Entry(filter_frame, width=20)
        self.article_filter_entry.pack(side=tk.LEFT, padx=5)
        
        ttk.Label(filter_frame, text="Produktname:").pack(side=tk.LEFT, padx=5)
        self.product_filter_entry = ttk.Entry(filter_frame, width=20)
        self.product_filter_entry.pack(side=tk.LEFT, padx=5)
        
        # Gefundene Produkte Frame
        products_frame = ttk.LabelFrame(self.root, text="Gefundene Produkte", padding="10")
        products_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Produkte Listbox mit Scrollbar
        list_frame = ttk.Frame(products_frame)
        list_frame.pack(fill=tk.BOTH, expand=True)
        
        scrollbar = ttk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.products_listbox = tk.Listbox(list_frame, yscrollcommand=scrollbar.set, 
                                          selectmode=tk.MULTIPLE, height=10)
        self.products_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.products_listbox.yview)
        
        # Buttons Frame
        buttons_frame = ttk.Frame(products_frame)
        buttons_frame.pack(fill=tk.X, pady=5)
        
        ttk.Button(buttons_frame, text="Alle auswählen", 
                  command=self.select_all_products).pack(side=tk.LEFT, padx=5)
        ttk.Button(buttons_frame, text="Auswahl aufheben", 
                  command=self.deselect_all_products).pack(side=tk.LEFT, padx=5)
        
        # Status und Log Frame
        log_frame = ttk.LabelFrame(self.root, text="Status & Protokoll", padding="10")
        log_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        self.log_text = scrolledtext.ScrolledText(log_frame, height=8, wrap=tk.WORD)
        self.log_text.pack(fill=tk.BOTH, expand=True)
        
        # Aktions Frame
        action_frame = ttk.Frame(self.root, padding="10")
        action_frame.pack(fill=tk.X)
        
        self.extract_button = ttk.Button(action_frame, text="Daten extrahieren", 
                                         command=self.extract_data, state=tk.DISABLED)
        self.extract_button.pack(side=tk.LEFT, padx=5)
        
        self.export_button = ttk.Button(action_frame, text="Nach Excel exportieren", 
                                        command=self.export_to_excel, state=tk.DISABLED)
        self.export_button.pack(side=tk.LEFT, padx=5)
        
        # Progress Bar
        self.progress = ttk.Progressbar(action_frame, mode='indeterminate')
        self.progress.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
    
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
            self.log("✓ API Schlüssel gespeichert")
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
            self.log(f"✓ PDF ausgewählt: {Path(filename).name}")
    
    def analyze_pdf(self):
        """PDF analysieren und Produkte finden"""
        if not self.pdf_path:
            messagebox.showwarning("Warnung", "Bitte wählen Sie zuerst eine PDF Datei")
            return
        
        if not self.config.get("api_key"):
            messagebox.showwarning("Warnung", "Bitte geben Sie einen API Schlüssel ein")
            return
        
        self.progress.start()
        self.log("🔍 Analysiere PDF...")
        
        thread = threading.Thread(target=self._analyze_pdf_thread)
        thread.daemon = True
        thread.start()
    
    def _analyze_pdf_thread(self):
        """PDF Analyse im Thread"""
        try:
            # PDF öffnen
            doc = fitz.open(self.pdf_path)
            self.log(f"📄 PDF geladen: {len(doc)} Seiten")
            
            # Text extrahieren
            self.pdf_text_by_page = {}
            for page_num in range(len(doc)):
                page = doc[page_num]
                text = page.get_text()
                self.pdf_text_by_page[page_num] = text
            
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
    
    def _identify_products(self):
        """Produkte mit OpenAI identifizieren"""
        if not self.openai_client:
            self.openai_client = OpenAI(api_key=self.config.get("api_key"))
        
        # Ersten paar Seiten analysieren um Produktmuster zu finden
        sample_text = "\n\n---PAGE BREAK---\n\n".join(
            [self.pdf_text_by_page[i] for i in range(min(5, len(self.pdf_text_by_page)))]
        )
        
        prompt = f"""Analysiere diesen PDF-Text aus einer Preisliste und identifiziere alle Produkte.
        
Textauszug:
{sample_text[:4000]}

Aufgabe:
1. Finde alle Produktnamen (z.B. Yulia, Piro2, Dida Idro, Kubicalor, etc.)
2. Finde die zugehörigen Artikelnummern/Codes
3. Gib eine Liste aller gefundenen Produkte zurück

Antworte im JSON Format:
{{
  "products": [
    {{"name": "Produktname", "patterns": ["mögliche Varianten"]}},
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
                self.products_listbox.insert(tk.END, product_name)
            
            self.extracted_products = products
            self.log(f"✓ {len(products)} Produkte gefunden")
            
        except Exception as e:
            self.log(f"❌ KI-Fehler: {str(e)}")
    
    def _analysis_complete(self):
        """Analyse abgeschlossen"""
        self.extract_button.config(state=tk.NORMAL)
        self.log("✓ Analyse abgeschlossen")
        messagebox.showinfo("Erfolg", "PDF Analyse abgeschlossen!")
    
    def select_all_products(self):
        """Alle Produkte auswählen"""
        self.products_listbox.select_set(0, tk.END)
    
    def deselect_all_products(self):
        """Alle Produkte abwählen"""
        self.products_listbox.select_clear(0, tk.END)
    
    def extract_data(self):
        """Daten extrahieren"""
        selected_indices = self.products_listbox.curselection()
        if not selected_indices:
            messagebox.showwarning("Warnung", "Bitte wählen Sie mindestens ein Produkt")
            return
        
        self.progress.start()
        self.log("📊 Extrahiere Produktdaten...")
        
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
                
                self.log(f"🔄 Extrahiere: {product_name}")
                
                # Relevante Seiten finden
                relevant_pages = []
                for page_num, text in self.pdf_text_by_page.items():
                    if product_name.lower() in text.lower():
                        relevant_pages.append(page_num)
                
                # Daten mit OpenAI extrahieren
                for page_num in relevant_pages[:3]:  # Max 3 Seiten pro Produkt
                    page_text = self.pdf_text_by_page[page_num]
                    
                    extraction_prompt = f"""Extrahiere alle Produktinformationen aus diesem Text für das Produkt "{product_name}".

Text:
{page_text}

Extrahiere folgende Informationen (falls vorhanden):
- Produktname
- Artikelnummer/Code
- Preis (€)
- Technische Daten (kW, Maße, Gewicht, etc.)
- Farben/Varianten
- Zubehör
- Alle anderen relevanten Daten

Antworte im JSON Format mit allen gefundenen Feldern:
{{
  "produktname": "...",
  "artikelnummer": "...",
  "preis": "...",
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
                    
                    # Artikelnummer Filter
                    if article_filter:
                        article_num = data.get("artikelnummer", "")
                        if article_filter.lower() not in article_num.lower():
                            continue
                    
                    all_extracted_data.append(data)
            
            self.all_extracted_data = all_extracted_data
            self.root.after(0, self._extraction_complete)
            
        except Exception as e:
            self.root.after(0, lambda: self.log(f"❌ Fehler: {str(e)}"))
            self.root.after(0, lambda: messagebox.showerror("Fehler", str(e)))
        finally:
            self.root.after(0, self.progress.stop)
    
    def _extraction_complete(self):
        """Extraktion abgeschlossen"""
        self.export_button.config(state=tk.NORMAL)
        self.log(f"✓ {len(self.all_extracted_data)} Datensätze extrahiert")
        messagebox.showinfo("Erfolg", f"{len(self.all_extracted_data)} Datensätze erfolgreich extrahiert!")
    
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
            self.log("💾 Exportiere nach Excel...")
            
            # Daten nach Produkttyp gruppieren
            grouped_data = {}
            for data in self.all_extracted_data:
                product = data.get("_produkt", "Sonstige")
                if product not in grouped_data:
                    grouped_data[product] = []
                grouped_data[product].append(data)
            
            # Excel Writer erstellen
            with pd.ExcelWriter(filename, engine='openpyxl') as writer:
                for product, items in grouped_data.items():
                    # Daten flach machen (verschachtelte Dictionaries expandieren)
                    flattened_items = self.flatten_data(items)
                    
                    # DataFrame erstellen
                    df = pd.DataFrame(flattened_items)
                    
                    # Sheet Name (max 31 Zeichen)
                    sheet_name = product[:31]
                    df.to_excel(writer, sheet_name=sheet_name, index=False)
                    
                    self.log(f"✓ Sheet erstellt: {sheet_name} ({len(items)} Einträge, {len(df.columns)} Spalten)")
            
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
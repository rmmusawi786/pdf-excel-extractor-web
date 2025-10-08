from flask import Flask, render_template, request, jsonify, send_file, session
from werkzeug.utils import secure_filename
import os
import json
import fitz  # PyMuPDF
from openai import OpenAI
import pandas as pd
from pathlib import Path
import tempfile
from datetime import datetime
import secrets

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', secrets.token_hex(16))

# Configuration
UPLOAD_FOLDER = tempfile.gettempdir()
ALLOWED_EXTENSIONS = {'pdf'}
MAX_FILE_SIZE = 50 * 1024 * 1024  # 50MB

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def get_openai_client():
    """Get OpenAI client with API key from environment or session"""
    api_key = session.get('api_key') or os.environ.get('OPENAI_API_KEY')
    if not api_key:
        return None
    return OpenAI(api_key=api_key)

@app.route('/')
def index():
    """Main page"""
    return render_template('index.html')

@app.route('/api/save-api-key', methods=['POST'])
def save_api_key():
    """Save API key to session"""
    data = request.json
    api_key = data.get('api_key', '').strip()
    
    if not api_key:
        return jsonify({'success': False, 'error': 'API key is required'}), 400
    
    # Test API key
    try:
        client = OpenAI(api_key=api_key)
        # Simple test call
        client.models.list()
        session['api_key'] = api_key
        return jsonify({'success': True, 'message': 'API key saved successfully'})
    except Exception as e:
        return jsonify({'success': False, 'error': f'Invalid API key: {str(e)}'}), 400

@app.route('/api/upload-pdf', methods=['POST'])
def upload_pdf():
    """Upload and process PDF file"""
    if 'file' not in request.files:
        return jsonify({'success': False, 'error': 'No file uploaded'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'success': False, 'error': 'No file selected'}), 400
    
    if not allowed_file(file.filename):
        return jsonify({'success': False, 'error': 'Only PDF files are allowed'}), 400
    
    try:
        # Save file
        filename = secure_filename(file.filename)
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        unique_filename = f"{timestamp}_{filename}"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
        file.save(filepath)
        
        # Extract text from PDF
        doc = fitz.open(filepath)
        page_count = len(doc)
        pdf_text_by_page = {}
        
        for page_num in range(page_count):
            page = doc[page_num]
            text = page.get_text()
            pdf_text_by_page[page_num] = text
        
        doc.close()
        
        # Store in session
        session['pdf_file'] = filepath
        session['pdf_text'] = pdf_text_by_page
        session['pdf_name'] = filename
        
        return jsonify({
            'success': True,
            'filename': filename,
            'page_count': page_count,
            'message': f'PDF loaded: {page_count} pages'
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/analyze-pdf', methods=['POST'])
def analyze_pdf():
    """Analyze PDF and identify products"""
    client = get_openai_client()
    
    if not client:
        return jsonify({'success': False, 'error': 'API key not configured'}), 400
    
    pdf_text = session.get('pdf_text')
    if not pdf_text:
        return jsonify({'success': False, 'error': 'No PDF loaded'}), 400
    
    try:
        # Get sample text from first few pages
        sample_pages = min(5, len(pdf_text))
        sample_text = "\n\n---PAGE BREAK---\n\n".join(
            [pdf_text[str(i)] for i in range(sample_pages)]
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
        
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"}
        )
        
        result = json.loads(response.choices[0].message.content)
        products = result.get("products", [])
        
        # Store products in session
        session['products'] = products
        
        return jsonify({
            'success': True,
            'products': products,
            'count': len(products)
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/extract-data', methods=['POST'])
def extract_data():
    """Extract data for selected products"""
    client = get_openai_client()
    
    if not client:
        return jsonify({'success': False, 'error': 'API key not configured'}), 400
    
    data = request.json
    selected_products = data.get('products', [])
    article_filter = data.get('article_filter', '').strip()
    product_filter = data.get('product_filter', '').strip()
    
    pdf_text = session.get('pdf_text')
    if not pdf_text:
        return jsonify({'success': False, 'error': 'No PDF loaded'}), 400
    
    try:
        all_extracted_data = []
        
        for product_name in selected_products:
            # Apply product filter
            if product_filter and product_filter.lower() not in product_name.lower():
                continue
            
            # Find relevant pages
            relevant_pages = []
            for page_num, text in pdf_text.items():
                if product_name.lower() in text.lower():
                    relevant_pages.append(int(page_num))
            
            # Extract data from relevant pages (max 3)
            for page_num in relevant_pages[:3]:
                page_text = pdf_text[str(page_num)]
                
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
                
                response = client.chat.completions.create(
                    model="gpt-4o",
                    messages=[{"role": "user", "content": extraction_prompt}],
                    response_format={"type": "json_object"}
                )
                
                extracted = json.loads(response.choices[0].message.content)
                extracted["_seite"] = page_num + 1
                extracted["_produkt"] = product_name
                
                # Apply article filter
                if article_filter:
                    article_num = extracted.get("artikelnummer", "")
                    if article_filter.lower() not in article_num.lower():
                        continue
                
                all_extracted_data.append(extracted)
        
        # Store extracted data in session
        session['extracted_data'] = all_extracted_data
        
        return jsonify({
            'success': True,
            'data': all_extracted_data,
            'count': len(all_extracted_data)
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/export-excel', methods=['POST'])
def export_excel():
    """Export data to Excel"""
    extracted_data = session.get('extracted_data')
    
    if not extracted_data:
        return jsonify({'success': False, 'error': 'No data to export'}), 400
    
    try:
        # Create temporary Excel file
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        excel_filename = f'extracted_data_{timestamp}.xlsx'
        excel_path = os.path.join(app.config['UPLOAD_FOLDER'], excel_filename)
        
        # Group data by product
        grouped_data = {}
        for data in extracted_data:
            product = data.get("_produkt", "Sonstige")
            if product not in grouped_data:
                grouped_data[product] = []
            grouped_data[product].append(data)
        
        # Flatten nested dictionaries
        def flatten_data(data_list):
            flattened_list = []
            for item in data_list:
                flattened_item = {}
                for key, value in item.items():
                    if isinstance(value, dict):
                        for sub_key, sub_value in value.items():
                            flattened_item[f"{key}_{sub_key}"] = sub_value
                    else:
                        flattened_item[key] = value
                flattened_list.append(flattened_item)
            return flattened_list
        
        # Create Excel file
        with pd.ExcelWriter(excel_path, engine='openpyxl') as writer:
            for product, items in grouped_data.items():
                flattened_items = flatten_data(items)
                df = pd.DataFrame(flattened_items)
                sheet_name = product[:31]
                df.to_excel(writer, sheet_name=sheet_name, index=False)
        
        # Store filename in session for download
        session['excel_file'] = excel_path
        
        return jsonify({
            'success': True,
            'filename': excel_filename,
            'download_url': '/api/download-excel'
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/download-excel')
def download_excel():
    """Download Excel file"""
    excel_file = session.get('excel_file')
    
    if not excel_file or not os.path.exists(excel_file):
        return jsonify({'success': False, 'error': 'File not found'}), 404
    
    return send_file(
        excel_file,
        as_attachment=True,
        download_name=os.path.basename(excel_file),
        mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )

@app.route('/api/clear-session', methods=['POST'])
def clear_session():
    """Clear session data"""
    # Clean up temporary files
    if 'pdf_file' in session:
        pdf_file = session['pdf_file']
        if os.path.exists(pdf_file):
            os.remove(pdf_file)
    
    if 'excel_file' in session:
        excel_file = session['excel_file']
        if os.path.exists(excel_file):
            os.remove(excel_file)
    
    session.clear()
    return jsonify({'success': True, 'message': 'Session cleared'})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
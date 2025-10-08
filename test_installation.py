"""
Test-Skript zur Überprüfung der Installation
"""

import sys
import importlib.util

def check_module(module_name, package_name=None):
    """Prüfe ob ein Modul installiert ist"""
    if package_name is None:
        package_name = module_name
    
    spec = importlib.util.find_spec(module_name)
    if spec is not None:
        print(f"✅ {package_name} ist installiert")
        return True
    else:
        print(f"❌ {package_name} ist NICHT installiert")
        return False

def main():
    print("=" * 60)
    print("  PDF zu Excel Extraktor - Installation Test")
    print("=" * 60)
    print()
    
    # Python Version
    print(f"Python Version: {sys.version}")
    print()
    
    # Prüfe erforderliche Module
    print("Überprüfe erforderliche Pakete:")
    print("-" * 60)
    
    required_modules = [
        ("fitz", "PyMuPDF"),
        ("openai", "openai"),
        ("pandas", "pandas"),
        ("openpyxl", "openpyxl"),
        ("tkinter", "tkinter (Standard-Bibliothek)")
    ]
    
    all_installed = True
    for module, package in required_modules:
        if not check_module(module, package):
            all_installed = False
    
    print()
    print("-" * 60)
    
    if all_installed:
        print("✅ Alle erforderlichen Pakete sind installiert!")
        print()
        print("Sie können die Anwendung jetzt starten:")
        print("  → Doppelklick auf start.bat")
        print("  → oder: python app_enhanced.py")
    else:
        print("❌ Einige Pakete fehlen!")
        print()
        print("Führen Sie folgende Befehle aus:")
        print("  pip install -r requirements.txt")
    
    print()
    print("=" * 60)

if __name__ == "__main__":
    main()
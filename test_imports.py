#!/usr/bin/env python
"""Prueba de importaciones del Sistema POS"""

import sys
import os

# Configurar encoding para Windows
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

print(f"Python version: {sys.version}")
print(f"Python path: {sys.executable}")
print("\n" + "="*50)
print("Probando importaciones...")
print("="*50 + "\n")

# Lista de módulos a probar
modules = [
    ("sqlalchemy", "SQLAlchemy", False),
    ("dotenv", "python-dotenv", False),
    ("loguru", "loguru", False),
    ("bcrypt", "bcrypt", False),
    ("reportlab", "reportlab", True),
    ("PIL", "Pillow", True),
    ("pandas", "pandas", True)
]

success = 0
failed = 0
optional_installed = 0
optional_missing = 0

for module, name, is_optional in modules:
    try:
        exec(f"import {module}")
        if is_optional:
            print(f"[OK] {name} - Instalado (opcional)")
            optional_installed += 1
        else:
            print(f"[OK] {name} - Instalado")
            success += 1
    except ImportError:
        if is_optional:
            print(f"[!] {name} - No instalado (opcional)")
            optional_missing += 1
        else:
            print(f"[X] {name} - NO INSTALADO (requerido)")
            failed += 1
    except Exception as e:
        if is_optional:
            print(f"[!] {name} - Error: {e}")
            optional_missing += 1
        else:
            print(f"[X] {name} - Error: {e}")
            failed += 1

print("\n" + "="*50)
print(f"Resumen:")
print(f"  Modulos requeridos: {success} OK, {failed} FALTAN")
print(f"  Modulos opcionales: {optional_installed} OK, {optional_missing} FALTAN")
print("="*50)

# Probar importaciones específicas del proyecto
print("\nProbando modulos del proyecto...")

try:
    sys.path.insert(0, os.getcwd())
    from src.database.connection import DatabaseManager
    print("[OK] DatabaseManager importado correctamente")
except Exception as e:
    print(f"[X] Error importando DatabaseManager: {e}")

try:
    from src.database.models import Usuario
    print("[OK] Modelo Usuario importado correctamente")
except Exception as e:
    print(f"[X] Error importando Usuario: {e}")

try:
    from src.utils.seed_data import seed_initial_data
    print("[OK] seed_data importado correctamente")
except Exception as e:
    print(f"[X] Error importando seed_data: {e}")

# Verificar estructura de archivos
print("\nVerificando estructura de archivos...")
required_files = [
    "src/database/__init__.py",
    "src/database/connection.py",
    "src/database/models.py",
    "src/utils/__init__.py",
    "src/utils/seed_data.py",
    "main.py",
    ".env"
]

for file in required_files:
    if os.path.exists(file):
        print(f"[OK] {file}")
    else:
        print(f"[X] {file} - NO ENCONTRADO")

print("\nPrueba completada")

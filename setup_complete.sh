#!/bin/bash

echo "====================================="
echo "Configuración completa del Sistema POS"
echo "====================================="

# Verificar Python
if ! command -v python &> /dev/null; then
    echo "❌ Python no encontrado"
    exit 1
fi

echo "✅ Python encontrado: $(python --version)"

# Crear estructura de carpetas
echo ""
echo "📁 Creando estructura de carpetas..."
mkdir -p src/{models,controllers,views,services,utils,database,api,config}
mkdir -p tests docs logs data reports config
mkdir -p .vscode

# Crear archivos __init__.py
find src -type d -exec touch {}/__init__.py \; 2>/dev/null || true
touch tests/__init__.py

# Crear entorno virtual
echo ""
echo "🐍 Creando entorno virtual..."
if [ -d "venv" ]; then
    echo "El entorno virtual ya existe"
else
    python -m venv venv
    if [ $? -eq 0 ]; then
        echo "✅ Entorno virtual creado"
    else
        echo "❌ Error al crear entorno virtual"
        exit 1
    fi
fi

# Activar entorno virtual
echo ""
echo "🔄 Activando entorno virtual..."
source venv/bin/activate 2>/dev/null || . venv/bin/activate

if [ $? -eq 0 ]; then
    echo "✅ Entorno virtual activado"
else
    echo "❌ Error al activar entorno virtual"
    exit 1
fi

# Actualizar pip
echo ""
echo "📦 Actualizando pip..."
python -m pip install --upgrade pip

# Instalar dependencias mínimas
echo ""
echo "📚 Instalando dependencias..."
pip install sqlalchemy python-dotenv loguru bcrypt

# Crear archivo .env
echo ""
echo "⚙️  Creando archivo .env..."
cat > .env << 'ENV'
APP_NAME=Sistema POS
APP_VERSION=1.0.0
ENVIRONMENT=development
DB_TYPE=sqlite
DB_PATH=data/pos_system.db
LOG_LEVEL=INFO
LOG_FILE=logs/pos_system.log
ENV

# Crear archivo .gitignore
echo ""
echo "📝 Creando .gitignore..."
cat > .gitignore << 'GITIGNORE'
__pycache__/
*.pyc
venv/
env/
data/*.db
logs/
*.log
.DS_Store
.env
GITIGNORE

# Crear main.py básico
echo ""
echo "💻 Creando main.py..."
cat > main.py << 'MAIN'
#!/usr/bin/env python
"""
Sistema POS - Punto de Venta
"""

import sys
import os
from pathlib import Path

# Configurar logging básico
try:
    from loguru import logger
    
    Path("logs").mkdir(exist_ok=True)
    logger.add("logs/pos_system.log", rotation="500 MB")
    
    logger.info("="*50)
    logger.info("Iniciando Sistema POS")
    logger.info("="*50)
    
    print("✅ Sistema POS iniciado correctamente")
    print(f"📦 Python: {sys.version}")
    print(f"📂 Directorio: {Path.cwd()}")
    print("\n🎯 Próximo paso: Desarrollar la interfaz gráfica")
    
except ImportError as e:
    print(f"❌ Error de importación: {e}")
    print("Ejecuta: pip install loguru")
    sys.exit(1)
except Exception as e:
    print(f"❌ Error: {e}")
    sys.exit(1)

if __name__ == "__main__":
    # Por ahora solo mostramos mensaje
    input("\nPresiona Enter para salir...")
MAIN

# Crear archivo de prueba
echo ""
echo "🧪 Creando prueba de importaciones..."
cat > test_imports.py << 'TEST'
#!/usr/bin/env python
"""Prueba de importaciones"""

import sys

print(f"Python version: {sys.version}")
print("\nProbando importaciones...\n")

modules = [
    "sqlalchemy",
    "dotenv",
    "loguru",
    "bcrypt"
]

for module in modules:
    try:
        exec(f"import {module}")
        print(f"✅ {module}")
    except ImportError as e:
        print(f"❌ {module}: {e}")

print("\n✅ Prueba completada")
TEST

echo ""
echo "====================================="
echo "✅ Configuración completada"
echo "====================================="
echo ""
echo "Para activar el entorno virtual:"
echo "  source venv/bin/activate"
echo ""
echo "Para probar importaciones:"
echo "  python test_imports.py"
echo ""
echo "Para ejecutar el sistema:"
echo "  python main.py"
echo ""
echo "Para salir del entorno virtual:"
echo "  deactivate"
echo ""


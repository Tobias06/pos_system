#!/usr/bin/env python
"""
Sistema POS - Punto de Venta
Versión: 1.0.0
"""

import sys
import os
from pathlib import Path
from loguru import logger
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

# Configurar logging
LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
LOG_FILE = os.getenv('LOG_FILE', 'logs/pos_system.log')

# Crear directorio de logs
Path(LOG_FILE).parent.mkdir(exist_ok=True)

# Configurar logger
logger.remove()
logger.add(
    sys.stderr,
    format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan> - <level>{message}</level>",
    level=LOG_LEVEL
)
logger.add(
    LOG_FILE,
    rotation="500 MB",
    retention="10 days",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name} - {message}",
    level="DEBUG"
)

# Agregar src al path
sys.path.insert(0, str(Path(__file__).parent))

def main():
    """Punto de entrada principal"""
    try:
        logger.info("="*50)
        logger.info(f"Iniciando {os.getenv('APP_NAME', 'POS System')} v{os.getenv('APP_VERSION', '1.0.0')}")
        logger.info("="*50)
        
        print("="*50)
        print("SISTEMA POS - PUNTO DE VENTA")
        print("="*50)
        print()
        
        # Inicializar base de datos
        from src.database.connection import DatabaseManager
        db = DatabaseManager()
        db.init_db()
        print("[OK] Base de datos inicializada")
        logger.info("Base de datos inicializada")
        
        # Cargar datos iniciales
        from src.utils.seed_data import seed_initial_data
        seed_initial_data()
        print("[OK] Datos iniciales cargados")
        
        print()
        print("Informacion del sistema:")
        print(f"  Base de datos: SQLite")
        print(f"  Ubicacion: {os.getenv('DB_PATH', 'data/pos_system.db')}")
        print(f"  Logs: {LOG_FILE}")
        print()
        print("Credenciales de acceso:")
        print("  Usuario: admin")
        print("  Contraseña: admin123")
        print()
        print("[OK] Sistema listo para usar")
        print()
        print("Proximos pasos:")
        print("  1. Desarrollar la interfaz grafica con tkinter")
        print("  2. Implementar modulo de ventas")
        print("  3. Crear reportes")
        
        logger.info("Sistema inicializado correctamente")
        
        # Mantener la ventana abierta
        input("\nPresiona Enter para salir...")
        
    except Exception as e:
        logger.exception(f"Error fatal: {e}")
        print(f"\n[ERROR] {e}")
        print("\nRevise el archivo de logs para mas detalles:")
        print(f"  {LOG_FILE}")
        sys.exit(1)
    finally:
        logger.info("Sistema cerrado")

if __name__ == "__main__":
    main()

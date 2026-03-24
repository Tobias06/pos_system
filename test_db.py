"""Prueba simple de base de datos"""

import sys
import os
from pathlib import Path

# Agregar src al path
sys.path.insert(0, str(Path(__file__).parent))

print("Probando DatabaseManager...")

try:
    from src.database.connection import DatabaseManager
    print("[OK] DatabaseManager importado")
    
    db = DatabaseManager()
    print("[OK] Instancia creada")
    
    db.init_db()
    print("[OK] Base de datos inicializada")
    
    from src.database.models import Usuario
    print("[OK] Modelos cargados")
    
    session = db.get_session()
    count = session.query(Usuario).count()
    print(f"[OK] Conexion exitosa. Usuarios en BD: {count}")
    
    session.close()
    db.close()
    
    print("\n[OK] Todo funciona correctamente!")
    
except Exception as e:
    print(f"[ERROR] {e}")
    import traceback
    traceback.print_exc()

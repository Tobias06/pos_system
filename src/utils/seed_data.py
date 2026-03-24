"""
Datos iniciales del sistema
"""

import bcrypt
from loguru import logger
from ..database.connection import DatabaseManager
from ..database.models import Usuario

def seed_initial_data():
    """Cargar datos iniciales si la base de datos está vacía"""
    db = DatabaseManager()
    session = db.get_session()
    
    try:
        # Verificar si ya hay usuarios
        usuario_count = session.query(Usuario).count()
        
        if usuario_count > 0:
            logger.info(f"Base de datos ya contiene {usuario_count} usuarios")
            return
        
        logger.info("Cargando datos iniciales...")
        
        # Crear usuario administrador
        password = "admin123"
        salt = bcrypt.gensalt()
        password_hash = bcrypt.hashpw(password.encode('utf-8'), salt)
        
        admin = Usuario(
            username="admin",
            password_hash=password_hash,
            email="admin@possystem.com",
            nombre_completo="Administrador del Sistema",
            activo=True
        )
        
        session.add(admin)
        session.commit()
        
        logger.info("Datos iniciales cargados correctamente")
        logger.info("Usuario admin creado - Contraseña: admin123")
        
    except Exception as e:
        session.rollback()
        logger.error(f"Error al cargar datos iniciales: {e}")
        raise
    finally:
        session.close()

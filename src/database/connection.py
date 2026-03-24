"""
Módulo de conexión a base de datos
"""

import os
from pathlib import Path
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, scoped_session
from loguru import logger

class DatabaseManager:
    """Gestor de conexión a base de datos"""
    
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        if self._initialized:
            return
        self._initialized = True
        
        # Obtener ruta de la base de datos
        db_path = os.getenv('DB_PATH', 'data/pos_system.db')
        
        # Crear directorio si no existe
        Path(db_path).parent.mkdir(exist_ok=True)
        
        # Crear engine de SQLAlchemy
        self.engine = create_engine(
            f'sqlite:///{db_path}',
            connect_args={'check_same_thread': False},
            echo=False  # Cambiar a True para ver SQL
        )
        
        # Crear sesión
        self.Session = scoped_session(sessionmaker(bind=self.engine))
        
        logger.info(f"Base de datos inicializada: {db_path}")
    
    def init_db(self):
        """Inicializar la base de datos creando las tablas"""
        try:
            from .models import Base
            Base.metadata.create_all(self.engine)
            logger.info("Tablas de base de datos creadas/verificadas")
        except Exception as e:
            logger.error(f"Error al crear tablas: {e}")
            raise
    
    def get_session(self):
        """Obtener una sesión de base de datos"""
        return self.Session()
    
    def close(self):
        """Cerrar la conexión a la base de datos"""
        self.Session.remove()
        self.engine.dispose()
        logger.info("Conexión a base de datos cerrada")

# Para facilitar la importación
def get_db():
    """Obtener instancia de DatabaseManager"""
    return DatabaseManager()

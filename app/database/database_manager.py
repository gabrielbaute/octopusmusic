"""
Módulo para la gestión del motor y sesiones de base de datos asíncronas.
"""
import logging
from sqlmodel import SQLModel
from typing import AsyncGenerator
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession

from app.database import models 
from app.settings import Settings, settings

class DatabaseManager:
    """
    Administrador de conexiones a la base de datos SQLite utilizando SQLAlchemy y SQLModel.
    Implementa un patrón singleton para garantizar una única instancia del motor.
    """
    _instance = None

    def __new__(cls, *args, **kwargs):
        """
        Implementa el patrón singleton para asegurar una única instancia del DatabaseManager.
        """
        if cls._instance is None:
            cls._instance = super(DatabaseManager, cls).__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self, settings: Settings):
        """
        Inicializa el motor asíncrono con los parámetros de optimización de SQLite definidos en el módulo de Settings.

        Args:
            settings (Settings): Configuración global de la aplicación.
        """
        if self._initialized:
            return
            
        self.logger = logging.getLogger(self.__class__.__name__)
        self.logger.info(f"Inicializando motor en: {settings.DATABASE_URL}")
        
        self.engine = create_async_engine(
            url=settings.DATABASE_URL,
            echo=settings.DATABASE_ECHO,
            pool_size=settings.DATABASE_POOL_SIZE,
            max_overflow=settings.DATABASE_POOL_TIMEOUT,
            pool_recycle=settings.DATABASE_POOL_RECYCLE,
            pool_pre_ping=settings.DATABASE_POOL_PRE_PING,
            connect_args={"check_same_thread": False}
        )
        
        self.async_session_maker = async_sessionmaker(
            self.engine, 
            class_=AsyncSession, 
            expire_on_commit=False
        )
        self._initialized: bool = True

    async def init_db(self) -> None:
        """
        Crea las tablas en la base de datos si no existen.

        Returns:
            None
        """
        try:
            async with self.engine.begin() as conn:
                await conn.run_sync(SQLModel.metadata.create_all)
            self.logger.info("Base de datos inicializada correctamente.")
        except Exception as e:
            self.logger.error(f"Error al inicializar la base de datos: {e}")
            raise

    async def get_session(self) -> AsyncGenerator[AsyncSession, None]:
        """
        Provee una sesión asíncrona para inyección de dependencias.

        Yields:
            AsyncSession: Sesión activa vinculada al motor asíncrono.
        """
        async with self.async_session_maker() as session:
            try:
                yield session
            finally:
                await session.close()

# Instancia única para la app
db_manager = DatabaseManager(settings=settings)
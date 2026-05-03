from pathlib import Path
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

from app.settings.app_version import __version__

class Settings(BaseSettings):
    """
    Configuración centralizada de OctopusMusic.

    Attributes:
        APP_NAME (str): Nombre de la aplicación.
        APP_VERSION (str): Versión de la aplicación.
        HOME_DIR (Path): Directorio de inicio de la aplicación.
        DATA_DIR (Path): Directorio de datos.
        LOGS_DIR (Path): Directorio de logs.
        INSTANCE_DIR (Path): Directorio de instancia.
        SETTINGS_DIR (Path): Directorio de configuración.
        API_HOST (str): Host de la API.
        API_PORT (int): Puerto de la API.
        API_RELOAD (bool): Modo de recarga de la API.
        API_LOG_LEVEL (str): Nivel de registro de la API.
        DATABASE_URL (str): URL de la base de datos.
        DATABASE_ECHO (bool): Echo de la base de datos.
        DATABASE_POOL_SIZE (int): Tamaño del pool de conexiones.
        DATABASE_POOL_RECYCLE (int): Tiempo de ciclo del pool de conexiones.
        DATABASE_POOL_TIMEOUT (int): Timeout del pool de conexiones.
        DATABASE_POOL_PRE_PING (bool): Pre-ping del pool de conexiones.
        SECRET_KEY (str): Clave secreta para la aplicación.
        SECURITY_PASSWORD_SALT (str): Sal para el hashing de contraseñas.
        JWT_SECRET_KEY (str): Clave secreta para el JWT.
        ALGORITHM (str): Algoritmo de encriptación.
        ACCESS_TOKEN_EXPIRE_MINUTES (int): Expiración del token de acceso.
        REFRESH_TOKEN_EXPIRE_MINUTES (int): Expiración del token de actualización.
    """
    # ------------ APP INFO ------------
    APP_NAME: str = "OctopusMusic"
    APP_VERSION: str = __version__

    # ------------ DIRECTORIOS ------------
    HOME_DIR: Path = Field(default_factory=lambda: Path.home() / f".{Settings.APP_NAME.lower()}")
    DATA_DIR: Path = Field(default_factory=lambda: Settings.HOME_DIR / "data")
    LOGS_DIR: Path = Field(default_factory=lambda: Settings.HOME_DIR / "logs")
    INSTANCE_DIR: Path = Field(default_factory=lambda: Settings.HOME_DIR / "instance")
    SETTINGS_DIR: Path = Field(default_factory=lambda: Settings.HOME_DIR / "settings")

    # ------------ API ------------ 
    API_HOST: str = "127.0.0.1"
    API_PORT: int = 8000
    API_RELOAD: bool = False
    API_LOG_LEVEL: str = "info"

    # ------------ DATABASE ------------
    DATABASE_URL: str = str(f"sqlite+aiosqlite:///{INSTANCE_DIR / f'{APP_NAME.lower()}.db'}")
    DATABASE_ECHO: bool = False
    DATABASE_POOL_SIZE: int = 5
    DATABASE_POOL_RECYCLE: int = 3600
    DATABASE_POOL_TIMEOUT: int = 30
    DATABASE_POOL_PRE_PING: bool = True

    # ------------ SEGURIDAD ------------
    SECRET_KEY: str = "placeholder-dev-key"
    SECURITY_PASSWORD_SALT: str = "placeholder-salt"
    JWT_SECRET_KEY: str = "placeholder-jwt-key"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    REFRESH_TOKEN_EXPIRE_MINUTES: int = 10080

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )
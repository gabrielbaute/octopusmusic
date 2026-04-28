from uuid import UUID
from typing import Optional
from datetime import datetime
from pydantic import BaseModel, EmailStr, ConfigDict

from app.enums.user_role_enum import UserRole

class UserResponse(BaseModel):
    """
    Esquema de respuesta para un Usuario.

    Attributes:
        id (UUID): Identificador único del usuario.
        username (str): Nombre de usuario del usuario.
        email (EmailStr): Dirección de correo electrónico del usuario.
        created_at (datetime): Fecha y hora de creación del usuario.
        last_login (datetime): Fecha y hora del último inicio de sesión del usuario.
        is_active (bool): Indica si el usuario está activo.
        role (UserRole): Rol del usuario.
    """
    id: UUID
    username: str
    email: EmailStr
    created_at: datetime
    last_login: Optional[datetime] = None
    is_active: bool
    role: UserRole

    config = ConfigDict(from_attributes=True)

class UserCreate(BaseModel):
    """
    Esquema para crear un nuevo Usuario.

    Attributes:
        username (str): Nombre de usuario del usuario.
        email (EmailStr): Dirección de correo electrónico del usuario.
        password (str): Contraseña del usuario.
        role (UserRole): Rol del usuario.
    """
    username: str
    email: EmailStr
    password: str
    role: UserRole = UserRole.USER

class UserUpdate(BaseModel):
    """
    Esquema para actualizar un Usuario existente.

    Attributes:
        email (EmailStr): Dirección de correo electrónico del usuario.
        password (str): Contraseña del usuario.
        username (str): Nombre de usuario del usuario.
        role (UserRole): Rol del usuario.
        is_active (bool): Indica si el usuario está activo.
    """
    email: EmailStr
    password: str
    username: str
    role: UserRole
    is_active: bool
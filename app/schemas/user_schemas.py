from uuid import UUID
from typing import Optional
from datetime import datetime
from pydantic import BaseModel, EmailStr, ConfigDict, computed_field, Field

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
        profile_picture_url (str): URL de la imagen de perfil del usuario.
    """
    id: UUID
    username: str
    email: EmailStr
    created_at: datetime
    last_login: Optional[datetime] = None
    is_active: bool
    role: UserRole

    model_config = ConfigDict(from_attributes=True)

    @computed_field
    @property
    def profile_picture_url(self) -> Optional[str]:
        """
        Computed field para obtener la URL de la imagen de perfil del usuario.

        Returns:
            Optional[str]: URL de la imagen de perfil del usuario o None si no tiene una.
        """
        if self.id:
            return f"/api/v1/users/{self.id}/profile-picture"
        return None

class UserCreate(BaseModel):
    """
    Esquema para crear un nuevo Usuario.

    Attributes:
        username (str): Nombre de usuario del usuario.
        email (EmailStr): Dirección de correo electrónico del usuario.
        password (str): Contraseña del usuario.
        role (UserRole): Rol del usuario.
        profile_picture_path (str): Ruta de la imagen de perfil del usuario.
    """
    username: str = Field(..., min_length=3, max_length=50)
    email: EmailStr
    password: str = Field(..., min_length=8, max_length=100)
    role: UserRole = UserRole.USER
    profile_picture_path: Optional[str] = None

class UserUpdate(BaseModel):
    """
    Esquema para actualizar un Usuario existente.

    Attributes:
        email (EmailStr): Dirección de correo electrónico del usuario.
        password (str): Contraseña del usuario.
        username (str): Nombre de usuario del usuario.
        role (UserRole): Rol del usuario.
        is_active (bool): Indica si el usuario está activo.
        profile_picture_path (str): Ruta de la imagen de perfil del usuario.
    """
    email: Optional[EmailStr] = None
    password: Optional[str] = None
    username: Optional[str] = None
    role: Optional[UserRole] = None
    is_active: Optional[bool] = None
    profile_picture_path: Optional[str] = None
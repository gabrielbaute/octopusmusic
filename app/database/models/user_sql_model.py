from uuid import UUID, uuid4
from datetime import datetime
from typing import Optional, List, TYPE_CHECKING
from sqlmodel import Field, Relationship, SQLModel

from app.enums.user_role_enum import UserRole
if TYPE_CHECKING:
    from app.database.models.scrobble_sql_model import ScrobbleSQLModel

class UserSQLModel(SQLModel, table=True):
    """
    Modelo de un Usuario en la base de datos.
    
    Attributes:
        id (UUID): Identificador único del usuario en la base de datos.
        username (str): Nombre de usuario del usuario.
        password_hash (str): Contraseña hasheada del usuario.
        email (str): Dirección de correo electrónico del usuario.
        created_at (datetime): Fecha y hora de creación del usuario.
        last_login (datetime): Fecha y hora del último inicio de sesión del usuario.
        is_active (bool): Indica si el usuario está activo.
        role (UserRole): Rol del usuario.
        profile_picture_path (str): Ruta de la imagen de perfil del usuario.
    """
    __tablename__ = "user"
    
    id: Optional[UUID] = Field(default_factory=uuid4, primary_key=True)
    username: str = Field(index=True)
    password_hash: str
    email: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
    last_login: Optional[datetime] = None
    is_active: bool = True
    role: UserRole = UserRole.USER
    profile_picture_path: Optional[str] = None

    # Relaciones
    scrobbles: List["ScrobbleSQLModel"] = Relationship(back_populates="user")
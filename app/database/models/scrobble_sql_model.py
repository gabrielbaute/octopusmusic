from uuid import UUID
from datetime import datetime
from typing import Optional, TYPE_CHECKING
from sqlmodel import Field, Relationship, SQLModel

if TYPE_CHECKING:
    from app.database.models.user_sql_model import UserSQLModel

class ScrobbleSQLModel(SQLModel, table=True):
    """
    Modelo de un Scrobble en la base de datos.

    Attributes:
        id (int): Identificador único del scrobble en la base de datos.
        track_id (UUID): Identificador único del track asociado al scrobble.
        played_at (datetime): Fecha y hora en la que se reprodujo el track.
        completed (bool): Indicador si la pista ha sido completada.
    """
    __tablename__ = "scrobble"

    id: Optional[int] = Field(default=None, primary_key=True)
    track_id: UUID = Field(foreign_key="track.id")
    played_at: datetime = Field(default_factory=datetime.utcnow)
    completed: bool = True

    # FK y Relaciones
    user_id: Optional[int] = Field(default=None, foreign_key="user.id")
    user: Optional["UserSQLModel"] = Relationship(back_populates="scrobbles")
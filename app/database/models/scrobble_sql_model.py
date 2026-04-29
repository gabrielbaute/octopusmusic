from uuid import uuid4, UUID
from datetime import datetime
from typing import Optional, TYPE_CHECKING
from sqlmodel import Field, Relationship, SQLModel

from app.enums.play_type_enum import PlayType
from app.enums.play_source_enum import PlaySource
if TYPE_CHECKING:
    from app.database.models.user_sql_model import UserSQLModel
    from app.database.models.track_sql_model import TrackSQLModel

class ScrobbleSQLModel(SQLModel, table=True):
    """
    Modelo de un Scrobble en la base de datos.

    Attributes:
        id (UUID): Identificador único del scrobble en la base de datos.
        track_id (UUID): Identificador único del track asociado al scrobble.
        user_id (Optional[UUID]): Identificador único del usuario asociado al scrobble.
        played_at (datetime): Fecha y hora en la que se reprodujo el track.
        completed (bool): Indicador si la pista ha sido completada.
        playback_duration (Optional[int]): Duración de la reproducción en segundos.
        source (PlaySource): Fuente de la reproducción (e.g., "web", "mobile", "desktop").
        play_type (PlayType): Tipo de reproducción (e.g., "online", "offline").
        latitude (Optional[float]): Latitud de la ubicación de reproducción.
        longitude (Optional[float]): Longitud de la ubicación de reproducción.
        session_id (Optional[str]): Identificador de la sesión de reproducción.       
    """
    __tablename__ = "scrobble"

    id: Optional[UUID] = Field(default_factory=uuid4, primary_key=True)
    track_id: UUID = Field(foreign_key="track.id", index=True)
    user_id: Optional[UUID] = Field(default=None, foreign_key="user.id", index=True)
    played_at: datetime = Field(default_factory=datetime.utcnow, index=True)
    completed: bool = True
    playback_duration: Optional[int] = None
    source: PlaySource = Field(default=PlaySource.OTHER.value)
    play_type: PlayType = Field(default=PlayType.ONLINE)
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    session_id: Optional[str] = None

    # FK y Relaciones
    user: Optional["UserSQLModel"] = Relationship(back_populates="scrobbles")
    track: Optional["TrackSQLModel"] = Relationship(back_populates="scrobbles")
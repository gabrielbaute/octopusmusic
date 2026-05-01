from uuid import UUID
from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, ConfigDict

from app.enums import PlayType, PlaySource
from app.schemas.minimal_response_schemas import TrackMinimalResponse

class ScrobbleResponse(BaseModel):
    """
    Esquema de respuesta para un Scrobble.

    Attributes:
        id (UUID): Identificador único del scrobble.
        user_id (UUID): Identificador único del usuario que realizó el scrobble.
        played_at (datetime): Fecha y hora en que se reprodujo el track.
        completed (bool): Indicador de si la pista fue completada.
        playback_duration (Optional[int]): Duración de la reproducción en segundos.
        source (PlaySource): Fuente de reproducción (web, mobile, etc).
        play_type (PlayType): Tipo de reproducción (play, pause, etc).
        latitude (Optional[float]): Latitud de la ubicación de reproducción.
        longitude (Optional[float]): Longitud de la ubicación de reproducción.
        session_id (Optional[str]): Identificador de la sesión de reproducción.
        track (TrackMinimalResponse): Información del track asociado al scrobble.
    """
    id: UUID
    user_id: UUID
    played_at: datetime
    completed: bool
    playback_duration: Optional[int] = None
    source: PlaySource
    play_type: PlayType
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    session_id: Optional[str] = None
    track: TrackMinimalResponse
   
    model_config = ConfigDict(from_attributes=True)

class ScrobbleListResponse(BaseModel):
    """
    Esquema de respuesta para una lista de Scrobbles.

    Attributes:
        count (int): Cantidad total de scrobbles en la lista.
        page (int): Número de página.
        scrobbles (List[ScrobbleResponse]): Lista de scrobbles.
    """
    count: int
    page: int
    scrobbles: List[ScrobbleResponse] = []

    model_config = ConfigDict(from_attributes=True)

class ScrobbleCreate(BaseModel):
    """
    Esquema para crear un nuevo Scrobble.

    Attributes:
        track_id (UUID): Identificador único del track asociado al scrobble.
        user_id (UUID): Identificador único del usuario que realizó el scrobble.
        played_at (datetime): Fecha y hora en que se reprodujo el track.
        completed (bool): Indicador de si la pista fue completada.
        playback_duration (Optional[int]): Duración de la reproducción en segundos.
        source (PlaySource): Fuente de reproducción (web, mobile, etc).
        play_type (PlayType): Tipo de reproducción (play, pause, etc).
        latitude (Optional[float]): Latitud de la ubicación de reproducción.
        longitude (Optional[float]): Longitud de la ubicación de reproducción.
        session_id (Optional[str]): Identificador de la sesión de reproducción.
    """
    track_id: UUID
    user_id: UUID
    played_at: Optional[datetime] = None
    completed: bool
    playback_duration: Optional[int] = None
    source: PlaySource
    play_type: PlayType
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    session_id: Optional[str] = None

class ScrobbleUpdate(BaseModel):
    """
    Esquema para actualizar un Scrobble existente.

    Attributes:
        played_at (Optional[datetime]): Fecha y hora en que se reprodujo el track.
        completed (Optional[bool]): Indicador de si la pista fue completada.
        playback_duration (Optional[int]): Duración de la reproducción en segundos.
        source (Optional[PlaySource]): Fuente de reproducción (web, mobile, etc).
        play_type (Optional[PlayType]): Tipo de reproducción (play, pause, etc).
        latitude (Optional[float]): Latitud de la ubicación de reproducción.
        longitude (Optional[float]): Longitud de la ubicación de reproducción.
        session_id (Optional[str]): Identificador de la sesión de reproducción.
    """
    played_at: Optional[datetime] = None
    completed: Optional[bool] = None
    playback_duration: Optional[int] = None
    source: Optional[PlaySource] = None
    play_type: Optional[PlayType] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    session_id: Optional[str] = None
from uuid import UUID
from typing import Optional, List
from pydantic import BaseModel, ConfigDict

from app.schemas.artist_schemas import ArtistResponse

class TrackResponse(BaseModel):
    """
    Esquema de respuesta para un Track.

    Attributes:
        id (UUID): Identificador único del track.
        mb_id (UUID): Identificador único del track en MusicBrainz.
        title (str): Título del track.
        track_number (int): Número de la pista en el álbum.
        disc_number (int): Número del disco al que pertenece la pista.
        duration (float): Duración del track en segundos.
        file_path (str): Ruta al archivo físico del track.
        file_size (int): Tamaño del archivo físico del track en bytes.
        bitrate (int): Bitrate del track en kbps.
        lyrics (str): Letras del track.
        play_count (int): Contador de reproducciones del track.
        artists (List[ArtistResponse]): Lista de artistas asociados al track.
    """
    id: UUID
    mb_id: Optional[UUID] = None
    title: str
    track_number: int
    disc_number: int
    duration: float
    file_path: str
    file_size: int
    bitrate: Optional[int] = None
    lyrics: Optional[str] = None
    play_count: int
    artists: List[ArtistResponse]

    config = ConfigDict(from_attributes=True)

class TrackCreate(BaseModel):
    """
    Esquema para crear un nuevo Track.

    Attributes:
        mb_id (UUID): Identificador único del track en MusicBrainz.
        title (str): Título del track.
        track_number (int): Número de la pista en el álbum.
        disc_number (int): Número del disco al que pertenece la pista.
        duration (float): Duración del track en segundos.
        file_path (str): Ruta al archivo físico del track.
        file_size (int): Tamaño del archivo físico del track en bytes.
        bitrate (int): Bitrate del track en kbps.
        lyrics (str): Letras del track.
    """
    mb_id: Optional[UUID] = None
    title: str
    track_number: int
    disc_number: int = 1
    duration: float
    file_path: str
    file_size: int
    bitrate: Optional[int] = None
    lyrics: Optional[str] = None

class TrackUpdate(BaseModel):
    """
    Esquema para actualizar un Track existente.

    Attributes:
        mb_id (UUID): Identificador único del track en MusicBrainz.
        title (str): Título del track.
        track_number (int): Número de la pista en el álbum.
        disc_number (int): Número del disco al que pertenece la pista.
        duration (float): Duración del track en segundos.
        file_path (str): Ruta al archivo físico del track.
        file_size (int): Tamaño del archivo físico del track en bytes.
        bitrate (int): Bitrate del track en kbps.
        lyrics (str): Letras del track.
        play_count (int): Contador de reproducciones del track.
    """
    mb_id: Optional[UUID] = None
    title: Optional[str] = None
    track_number: Optional[int] = None
    disc_number: Optional[int] = None
    duration: Optional[float] = None
    file_path: Optional[str] = None
    file_size: Optional[int] = None
    bitrate: Optional[int] = None
    lyrics: Optional[str] = None
    play_count: Optional[int] = None

class TrackCountUpdate(BaseModel):
    """
    Esquema para actualizar el contador de reproducciones de un Track.

    Attributes:
        id (UUID): Identificador único del track.
        play_count (int): Contador de reproducciones del track.
    """
    id: UUID
    play_count: int
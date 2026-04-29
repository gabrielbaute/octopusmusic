from uuid import UUID
from typing import Optional, List
from pydantic import BaseModel, ConfigDict, computed_field

from app.schemas.album_schemas import AlbumMinimalResponse
from app.schemas.artist_schemas import ArtistMinimalResponse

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
        file_size (int): Tamaño del archivo físico del track en bytes.
        bitrate (int): Bitrate del track en kbps.
        lyrics (str): Letras del track.
        play_count (int): Contador de reproducciones del track.
        artists (List[ArtistMinimalResponse]): Lista de artistas asociados al track.
        album (AlbumMinimalResponse): Información del álbum al que pertenece el track.
        stream_url (str): URL para el streaming del audio del track.
    """
    id: UUID
    mb_id: Optional[UUID] = None
    title: str
    track_number: int
    disc_number: int
    duration: float
    file_size: int
    bitrate: Optional[int] = None
    lyrics: Optional[str] = None
    play_count: int
    artists: List[ArtistMinimalResponse] = []
    album: Optional[AlbumMinimalResponse] = None

    model_config = ConfigDict(from_attributes=True)

    @computed_field
    @property
    def stream_url(self) -> str:
        """
        URL para el streaming del audio. 
        El frontend usará esto en el tag <audio src="...">
        """
        return f"/api/v1/tracks/{self.id}/stream"
    
class TrackMinimalResponse(BaseModel):
    """
    Esquema de respuesta minimalista para un Track.

    Attributes:
        id (UUID): Identificador único del track.
        title (str): Título del track.
        duration (float): Duración del track en segundos.
        play_count (int): Contador de reproducciones del track.
    """
    id: UUID
    title: str
    duration: float
    play_count: int
    
    model_config = ConfigDict(from_attributes=True)

class TrackCreate(BaseModel):
    """
    Esquema para crear un nuevo Track.

    Attributes:
        mb_id (UUID): Identificador único del track en MusicBrainz.
        title (str): Título del track.
        track_number (int): Número de la pista en el álbum.
        album_id (UUID): Identificador único del álbum al que pertenece el track.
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
    album_id: UUID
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
        album_id (UUID): Identificador único del álbum al que pertenece el track.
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
    album_id: Optional[UUID] = None
    disc_number: Optional[int] = None
    duration: Optional[float] = None
    file_path: Optional[str] = None
    file_size: Optional[int] = None
    bitrate: Optional[int] = None
    lyrics: Optional[str] = None
    play_count: Optional[int] = None
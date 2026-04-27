from uuid import UUID
from pathlib import Path
from pydantic import BaseModel, ConfigDict
from typing import Optional, List, Tuple

class TrackMetadata(BaseModel):
    """
    Modelo pydantic para representar los metadatos de una canción.

    Attributes:
        id (UUID): Identificador único de la canción.
        track_title (str): Título de la canción.
        album (str): Título del álbum al que pertenece la canción.
        artists (List[str]): Artistas que interpretan la canción.
        album_artists (List[str]): Artistas que interpretan el álbum.
        year (int): Año de lanzamiento de la canción.
        genres (List[str]): Géneros de la canción.
        track_number (Tuple[int, int]): Número de la canción en el álbum.
        disc_number (Tuple[int, int]): Número del disco al que pertenece la canción.
        lyrics (Optional[str]): Letras de la canción.
        tempo (Optional[int]): Ritmo de la canción (BPM)
        duration (float): Duración de la canción.
        file_name (Path): Nombre del archivo de la canción.
        file_size (int): Tamaño del archivo de la canción.
    """
    id: Optional[UUID] = None
    track_title: str
    album: str
    artists: List[str]
    album_artists: List[str]
    year: int
    genres: List[str]
    track_number: Tuple[int, int]
    disc_number: Optional[Tuple[int, int]] = None
    lyrics: Optional[str] = None
    tempo: Optional[int] = None
    duration: float
    file_name: Path
    file_size: int

    model_config = ConfigDict(arbitrary_types_allowed=False)
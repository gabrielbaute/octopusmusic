from uuid import UUID
from typing import Optional, List
from pydantic import BaseModel, ConfigDict

from app.schemas.artist_schemas import ArtistResponse
from app.schemas.track_schemas import TrackResponse
from app.enums.release_type_enum import ReleaseType

class AlbumResponse(BaseModel):
    """
    Esquema de respuesta para un Album.

    Attributes:
        id (UUID): Identificador único del album.
        mbid_group (UUID): Identificador único del grupo al que pertenece el album en MusicBrainz.
        title (str): Título del album.
        release_year (int): Año de lanzamiento del album.
        release_type (ReleaseType): Tipo de lanzamiento del album (single, EP, etc).
        edition (str): Edición del album.
        cover_url (str): URL de la carátula del album.
        genre (List[str]): Géneros del album.
        verified (bool): Indica si el album ha sido verificado.
        artists (List[ArtistResponse]): Lista de artistas asociados al album.
        tracks (List[TrackResponse]): Lista de tracks asociados al album.
    """
    id: UUID
    mbid_group: Optional[UUID] = None
    title: str
    release_year: int
    release_type: Optional[ReleaseType] = None
    edition: Optional[str] = None
    cover_url: Optional[str] = None
    genre: Optional[List[str]] = None
    verified: bool
    
    # Relaciones
    artists: List[ArtistResponse]
    tracks: List[TrackResponse]
    
    config = ConfigDict(from_attributes=True)

class AlbumCreate(BaseModel):
    """
    Esquema para crear un nuevo Album.

    Attributes:
        mbid_group (UUID): Identificador único del grupo al que pertenece el album en MusicBrainz.
        title (str): Título del album.
        release_year (int): Año de lanzamiento del album.
        release_type (ReleaseType): Tipo de lanzamiento del album (single, EP, etc).
        edition (str): Edición del album.
        cover_url (str): URL de la carátula del album.
        genre (List[str]): Géneros del album.
    """
    mbid_group: Optional[UUID] = None
    title: str
    release_year: int
    release_type: Optional[ReleaseType] = None
    edition: Optional[str] = None
    cover_url: Optional[str] = None
    genre: Optional[List[str]] = None

class AlbumUpdate(BaseModel):
    """
    Esquema para actualizar un Album existente.

    Attributes:
        mbid_group (UUID): Identificador único del grupo al que pertenece el album en MusicBrainz.
        title (str): Título del album.
        release_year (int): Año de lanzamiento del album.
        release_type (ReleaseType): Tipo de lanzamiento del album (single, EP, etc).
        edition (str): Edición del album.
        cover_url (str): URL de la carátula del album.
        genre (List[str]): Géneros del album.
        verified (bool): Indica si el album ha sido verificado.
    """
    mbid_group: Optional[UUID] = None
    title: Optional[str] = None
    release_year: Optional[int] = None
    release_type: Optional[ReleaseType] = None
    edition: Optional[str] = None
    cover_url: Optional[str] = None
    genre: Optional[List[str]] = None
    verified: Optional[bool] = None
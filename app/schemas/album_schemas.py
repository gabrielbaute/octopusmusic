from uuid import UUID
from typing import Optional, List
from pydantic import BaseModel, ConfigDict, computed_field

from app.schemas.track_schemas import TrackResponse
from app.enums.release_type_enum import ReleaseType
from app.schemas.artist_schemas import ArtistMinimalResponse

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
        genre (List[str]): Géneros del album.
        verified (bool): Indica si el album ha sido verificado.
        tracks (List[TrackResponse]): Lista de tracks asociados al album.
        cover_url (str): URL de la carátula del album.
        track_count (int): Número de tracks asociados al album.
    """
    id: UUID
    mbid_group: Optional[UUID] = None
    album_artist: Optional[ArtistMinimalResponse] = None
    title: str
    release_year: int
    release_type: Optional[ReleaseType] = None
    edition: Optional[str] = None
    genre: List[str] = []
    verified: bool = False
    cover_url: Optional[str] = None
    # Relaciones
    tracks: List[TrackResponse]
    
    model_config = ConfigDict(from_attributes=True)

    @computed_field
    @property
    def cover_url(self) -> Optional[str]:
        """
        Computed field para obtener la URL de la carátula del album a partir de su ruta local.

        Returns:
            Optional[str]: URL de la carátula del album o None si no se encuentra la ruta.
        """
        return f"/api/v1/albums/{self.id}/cover"
    
    @computed_field
    @property
    def track_count(self) -> int:
        """
        Computed field para obtener el número de tracks asociados al album.

        Returns:
            int: Número de tracks asociados al album.
        """
        return len(self.tracks)

class AlbumMinimalResponse(BaseModel):
    """
    Esquema de respuesta minimalista para un Album, utilizado para relaciones.

    Attributes:
        id (UUID): Identificador único del album.
        title (str): Título del album.
        release_year (int): Año de lanzamiento del album.
        release_type (ReleaseType): Tipo de lanzamiento del album (single, EP, etc).
        cover_url (str): URL de la carátula del album.
    """
    id: UUID
    title: str
    release_year: int
    release_type: Optional[ReleaseType] = None

    model_config = ConfigDict(from_attributes=True)

    @computed_field
    @property
    def cover_url(self) -> Optional[str]:
        """
        Computed field para obtener la URL de la carátula del album a partir de su ruta local.

        Returns:
            Optional[str]: URL de la carátula del album o None si no se encuentra la ruta.
        """
        return f"/api/v1/albums/{self.id}/cover"


class AlbumCreate(BaseModel):
    """
    Esquema para crear un nuevo Album.

    Attributes:
        mbid_group (UUID): Identificador único del grupo al que pertenece el album en MusicBrainz.
        title (str): Título del album.
        release_year (int): Año de lanzamiento del album.
        release_type (ReleaseType): Tipo de lanzamiento del album (single, EP, etc).
        edition (str): Edición del album.
        cover_path (str): Ruta de la carátula del album.
        genre (List[str]): Géneros del album.
    """
    mbid_group: Optional[UUID] = None
    title: str
    release_year: int
    release_type: Optional[ReleaseType] = None
    edition: Optional[str] = None
    cover_path: Optional[str] = None
    genre: List[str] = []

class AlbumUpdate(BaseModel):
    """
    Esquema para actualizar un Album existente.

    Attributes:
        mbid_group (UUID): Identificador único del grupo al que pertenece el album en MusicBrainz.
        title (str): Título del album.
        release_year (int): Año de lanzamiento del album.
        release_type (ReleaseType): Tipo de lanzamiento del album (single, EP, etc).
        edition (str): Edición del album.
        cover_path (str): Ruta de la carátula del album.
        genre (List[str]): Géneros del album.
        verified (bool): Indica si el album ha sido verificado.
    """
    mbid_group: Optional[UUID] = None
    title: Optional[str] = None
    release_year: Optional[int] = None
    release_type: Optional[ReleaseType] = None
    edition: Optional[str] = None
    cover_path: Optional[str] = None
    genre: Optional[List[str]] = None
    verified: Optional[bool] = None
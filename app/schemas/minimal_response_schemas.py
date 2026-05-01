from uuid import UUID
from typing import Optional, List
from pydantic import BaseModel, ConfigDict, computed_field

from app.enums import ReleaseType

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
    album_id: Optional[UUID] = None
    
    model_config = ConfigDict(from_attributes=True)

    @computed_field
    def thumbnail_url(self) -> Optional[str]:
        """
        URL para la miniatura del track. El frontend usará esto para mostrar una imagen representativa del track.
        """
        return f"/api/v1/tracks/{self.album_id}/thumbnail"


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
    def cover_url(self) -> Optional[str]:
        """
        Computed field para obtener la URL de la carátula del album a partir de su ruta local.

        Returns:
            Optional[str]: URL de la carátula del album o None si no se encuentra la ruta.
        """
        return f"/api/v1/albums/{self.id}/cover"
    
class ArtistMinimalResponse(BaseModel):
    """
    Esquema de respuesta minimalista para un Artista, utilizado para relaciones.

    Attributes:
        id (UUID): Identificador único del artista.
        name (str): Nombre del artista.
    """
    id: UUID
    name: str

    model_config = ConfigDict(from_attributes=True)

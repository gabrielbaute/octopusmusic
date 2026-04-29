from uuid import UUID
from typing import Optional, List
from pydantic import BaseModel, ConfigDict, computed_field

from app.schemas.album_schemas import AlbumMinimalResponse

class ArtistResponse(BaseModel):
    """
    Esquema de respuesta para un Artista.

    Attributes:
        id (UUID): Identificador único del artista.
        mb_id (UUID): Identificador único del artista en MusicBrainz.
        name (str): Nombre del artista.
        biography (str): Biografía del artista.
        country (str): País de origen del artista.
        image_url (str): URL de la imagen del artista.
    """
    id: UUID
    mb_id: Optional[UUID] = None
    name: str
    biography: Optional[str] = None
    country: Optional[str] = None
    # Relaciones
    albums: List[AlbumMinimalResponse] = []

    model_config = ConfigDict(from_attributes=True)

    @computed_field
    @property
    def image_url(self) -> Optional[str]:
        """
        Computed field para obtener la URL de la imagen del artista a partir de su ruta local.

        Returns:
            Optional[str]: URL de la imagen del artista o None si no se encuentra la ruta.
        """
        if self.id:
            return f"/api/v1/artists/{self.id}/image"
        return None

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

class ArtistCreate(BaseModel):
    """
    Esquema para crear un nuevo Artista.

    Attributes:
        mb_id (UUID): Identificador único del artista en MusicBrainz.
        name (str): Nombre del artista.
        biography (str): Biografía del artista.
        image_path (str): Ruta de la imagen del artista.
        country (str): País de origen del artista.
    """
    mb_id: Optional[UUID] = None
    name: str
    biography: Optional[str] = None
    image_path: Optional[str] = None
    country: Optional[str] = None

class ArtistUpdate(BaseModel):
    """
    Esquema para actualizar un Artista existente.

    Attributes:
        mb_id (UUID): Identificador único del artista en MusicBrainz.
        name (str): Nombre del artista.
        biography (str): Biografía del artista.
        image_path (str): Ruta de la imagen del artista.
        country (str): País de origen del artista.
    """
    mb_id: Optional[UUID] = None
    name: Optional[str] = None
    biography: Optional[str] = None
    image_path: Optional[str] = None
    country: Optional[str] = None
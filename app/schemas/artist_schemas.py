from uuid import UUID
from typing import Optional
from pydantic import BaseModel, ConfigDict

class ArtistResponse(BaseModel):
    """
    Esquema de respuesta para un Artista.

    Attributes:
        id (UUID): Identificador único del artista.
        mb_id (UUID): Identificador único del artista en MusicBrainz.
        name (str): Nombre del artista.
        biography (str): Biografía del artista.
        image_url (str): URL de la imagen del artista.
        country (str): País de origen del artista.
    """
    id: UUID
    mb_id: Optional[UUID] = None
    name: str
    biography: Optional[str] = None
    image_url: Optional[str] = None
    country: Optional[str] = None

    config = ConfigDict(from_attributes=True)

class ArtistCreate(BaseModel):
    """
    Esquema para crear un nuevo Artista.

    Attributes:
        mb_id (UUID): Identificador único del artista en MusicBrainz.
        name (str): Nombre del artista.
        biography (str): Biografía del artista.
        image_url (str): URL de la imagen del artista.
        country (str): País de origen del artista.
    """
    mb_id: Optional[UUID] = None
    name: str
    biography: Optional[str] = None
    image_url: Optional[str] = None
    country: Optional[str] = None

class ArtistUpdate(BaseModel):
    """
    Esquema para actualizar un Artista existente.

    Attributes:
        mb_id (UUID): Identificador único del artista en MusicBrainz.
        name (str): Nombre del artista.
        biography (str): Biografía del artista.
        image_url (str): URL de la imagen del artista.
        country (str): País de origen del artista.
    """
    mb_id: Optional[UUID] = None
    name: str
    biography: Optional[str] = None
    image_url: Optional[str] = None
    country: Optional[str] = None
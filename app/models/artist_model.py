from uuid import UUID
from typing import Optional
from pydantic import BaseModel, ConfigDict, Field

from app.enums.role_artist_enum import RoleArtist

class ArtistMetadata(BaseModel):
    """
    Modelo pydantic para representar los metadatos de un artista.

    Attributes:
        name (str): Nombre del artista.
        mbid (Optional[UUID]): id de musicbrainz del artista.
        role (RoleArtist): Rol del artista en la canción (featured o artista de album).
    """
    name: str
    mbid: Optional[UUID] = None
    role: Optional[RoleArtist] = Field(default=RoleArtist.ALBUM_ARTIST)

    model_config = ConfigDict(arbitrary_types_allowed=True)
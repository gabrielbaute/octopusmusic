from uuid import UUID
from typing import Optional, List
from pydantic import BaseModel, ConfigDict

from app.models.artist_model import ArtistMetadata
from app.models.track_model import TrackMetadata
from app.enums.release_type_enum import ReleaseType

class AlbumMetadata(BaseModel):
    """
    Modelo pydantic para representar los metadatos de un álbum.

    Attributes:
        title (str): Título del álbum.
        mbid_group (Optional[UUID]): id de musicbrainz del grupo al que pertenece el álbum.
        mbid_release (Optional[UUID]): id de musicbrainz de la edición específica del álbum.
        edition (Optional[str]): Edición del álbum.
        release_year (int): Año de lanzamiento del álbum.
        genre (Optional[str]): Género del álbum.
        artists (List[ArtistMetadata]): Artistas que interpretan el álbum.
        tracks (List[TrackMetadata]): Canciones que forman el álbum.
        verified (bool): Indica si el álbum ha sido verificado por el administrador.
    """
    title: str
    mbid_group: Optional[UUID] = None
    mbid_release: Optional[UUID] = None
    edition: Optional[str] = None
    release_year: int
    release_type: Optional[ReleaseType] = None
    genre: Optional[str] = None
    artists: List[ArtistMetadata]
    tracks: List[TrackMetadata]
    verified: bool = False

    model_config = ConfigDict(arbitrary_types_allowed=False)

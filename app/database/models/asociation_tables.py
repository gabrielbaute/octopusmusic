from uuid import UUID
from typing import Optional
from sqlmodel import Field, SQLModel

class TrackArtistLink(SQLModel, table=True):
    """
    Tabla de asociación entre artistas y pistas.

    Attributes:
        track_id (UUID): Identificador único de la pista.
        artist_id (UUID): Identificador único del artista.
    """
    track_id: Optional[UUID] = Field(default=None, foreign_key="track.id", primary_key=True)
    artist_id: Optional[UUID] = Field(default=None, foreign_key="artist.id", primary_key=True)

class AlbumArtistLink(SQLModel, table=True):
    """
    Tabla de asociación entre artistas y álbumes.

    Attributes:
        artist_id (UUID): Identificador único del artista.
        album_id (UUID): Identificador único del álbum.
    """
    album_id: Optional[UUID] = Field(default=None, foreign_key="album.id", primary_key=True)
    artist_id: Optional[UUID] = Field(default=None, foreign_key="artist.id", primary_key=True)
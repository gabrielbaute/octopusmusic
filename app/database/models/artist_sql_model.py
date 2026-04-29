from uuid import UUID, uuid4
from typing import List, Optional, TYPE_CHECKING
from sqlmodel import Field, Relationship, SQLModel

if TYPE_CHECKING:
    from app.database.models.album_sql_model import AlbumSQLModel
    from app.database.models.track_sql_model import TrackSQLModel
    from app.database.models.asociation_tables import AlbumArtistLink
    from app.database.models.asociation_tables import TrackArtistLink

class ArtistSQLModel(SQLModel, table=True):
    """
    Modelo de un Artista en la base de datos
    
    Attributes:
        id (UUID): Identificador único del artista en la base de datos.
        mb_id (UUID): Identificador único del artista en MusicBrainz (Artist ID).
        name (str): Nombre del artista.
        biography (str): Biografía del artista.
        image_path (str): Ruta de la imagen del artista.
        country (str): País de origen del artista.
    """
    __tablename__ = "artist"
    
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    mb_id: Optional[UUID] = None
    name: str = Field(index=True)
    biography: Optional[str] = None
    image_path: Optional[str] = None
    country: Optional[str] = None
    
    # Relaciones
    albums: List["AlbumSQLModel"] = Relationship(back_populates="artists", link_model=AlbumArtistLink)
    tracks: List["TrackSQLModel"] = Relationship(back_populates="artists", link_model=TrackArtistLink)
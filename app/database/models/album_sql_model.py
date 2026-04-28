from uuid import UUID
from typing import List, Optional, TYPE_CHECKING
from sqlmodel import Field, Relationship, SQLModel

if TYPE_CHECKING:
    from app.database.models.artist_sql_model import ArtistSQLModel
    from app.database.models.track_sql_model import TrackSQLModel
    from app.database.models.asociation_tables import AlbumArtistLink
    from app.enums.release_type_enum import ReleaseType

class AlbumSQLModel(SQLModel, table=True):
    """
    Modelo de un Album en la base de datos
    
    Attributes:
        id (UUID): Identificador único del album en la base de datos.
        mbid_group (UUID): Identificador único del grupo al que pertenece el album en MusicBrainz.
        title (str): Título del album.
        release_year (int): Año de lanzamiento del album.
        release_type (ReleaseType): Tipo de lanzamiento del album (single, EP, etc).
        edition (str): Edición del album.
        cover_path (str): Ruta al archivo físico de la carátula del album.
        genre (List[str]): Géneros del album.
        verified (bool): Indica si el album ha sido verificado.
    """
    __tablename__ = "album"
    
    id: UUID = Field(primary_key=True)
    mbid_group: Optional[UUID] = Field(index=True)
    title: str = Field(index=True)
    release_year: int
    release_type: Optional[ReleaseType] = None
    edition: Optional[str] = None
    cover_path: Optional[str] = None # Ruta local a la carátula redimensionada
    genre: List[str] = []
    verified: bool = Field(default=False)
    
    # Relaciones
    artists: List[ArtistSQLModel] = Relationship(back_populates="albums", link_model=AlbumArtistLink)
    tracks: List["TrackSQLModel"] = Relationship(back_populates="album")
from uuid import UUID, uuid4
from typing import List, Optional, TYPE_CHECKING
from sqlmodel import Field, Relationship, SQLModel

if TYPE_CHECKING:
    from app.database.models.artist_sql_model import ArtistSQLModel
    from app.database.models.album_sql_model import AlbumSQLModel
    from app.database.models.asociation_tables import TrackArtistLink
    from app.database.models.scrobble_sql_model import ScrobbleSQLModel

class TrackSQLModel(SQLModel, table=True):
    """
    Modelo de un Track en la base de datos.

    Attributes:
        id (UUID): Identificador único del track en la base de datos.
        mb_id (UUID): Identificador único del track en MusicBrainz (Recording ID).
        title (str): Título del track.
        track_number (int): Número de la pista en el álbum.
        disc_number (int): Número del disco al que pertenece la pista.
        duration (float): Duración del track en segundos.
        file_path (str): Ruta al archivo físico del track.
        file_size (int): Tamaño del archivo físico del track en bytes.
        bitrate (int): Bitrate del track en kbps.
        lyrics (str): Letras del track.
        play_count (int): Contador de reproducciones del track.
    """
    __tablename__ = "track"
    
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    mb_id: Optional[UUID] = None
    title: str = Field(index=True)
    track_number: int
    disc_number: int = Field(default=1)
    duration: float
    file_path: str
    file_size: int
    bitrate: Optional[int] = None
    lyrics: Optional[str] = None
    play_count: int = Field(default=0)
    
    # FKs y Relaciones
    album_id: UUID = Field(foreign_key="album.id")
    album: AlbumSQLModel = Relationship(back_populates="tracks")
    artists: List[ArtistSQLModel] = Relationship(back_populates="tracks", link_model=TrackArtistLink)
    scrobbles: List["ScrobbleSQLModel"] = Relationship(back_populates="track")
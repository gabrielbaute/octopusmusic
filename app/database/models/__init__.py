from app.database.models.album_sql_model import AlbumSQLModel
from app.database.models.artist_sql_model import ArtistSQLModel
from app.database.models.scrobble_sql_model import ScrobbleSQLModel
from app.database.models.track_sql_model import TrackSQLModel
from app.database.models.user_sql_model import UserSQLModel
from app.database.models.asociation_tables import AlbumArtistLink, TrackArtistLink

__all__ = [
    "AlbumSQLModel",
    "ArtistSQLModel",
    "ScrobbleSQLModel",
    "TrackSQLModel",
    "UserSQLModel",
    "AlbumArtistLink",
    "TrackArtistLink"
]
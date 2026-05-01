from app.schemas.user_schemas import UserCreate, UserResponse, UserUpdate
from app.schemas.album_schemas import AlbumCreate, AlbumResponse, AlbumUpdate
from app.schemas.artist_schemas import ArtistCreate, ArtistResponse, ArtistUpdate
from app.schemas.track_schemas import TrackCreate, TrackResponse, TrackUpdate
from app.schemas.minimal_response_schemas import TrackMinimalResponse, AlbumMinimalResponse, ArtistMinimalResponse
from app.schemas.auth_schemas import PasswordChange, PasswordResetConfirm, Token, TokenData, UserLogin
from app.schemas.scrobble_schemas import ScrobbleResponse, ScrobbleListResponse, ScrobbleCreate, ScrobbleUpdate
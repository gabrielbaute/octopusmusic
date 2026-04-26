from enum import StrEnum
from typing import List

class RoleArtist(StrEnum):
    """
    Rol de un artista en un track.

    Attributes:
        FEATURED (str): Artista colaborador o invitado
        ALBUM_ARTIST (str): Artista principal del album
    """
    FEATURED = "featured"
    ALBUM_ARTIST = "album_artist"

    def __str__(self):
        return self.value
    
    def to_list(self) -> List[str]:
        return [self.value]
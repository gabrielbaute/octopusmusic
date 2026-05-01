from enum import StrEnum
from typing import List, Optional

class PlayType(StrEnum):
    """
    Tipo de reproducción de un track.

    Attributes:
        ONLINE (str): Reproducción en línea.
        OFFLINE (str): Reproducción en línea.
    """
    ONLINE = "online"
    OFFLINE = "offline"

    def __str__(self):
        return self.value
    
    def to_list(self) -> List[str]:
        return [self.value]
    
    @staticmethod
    def map_to_play_type(play_type_str: str) -> Optional["PlayType"]:
        """
        Mapea una cadena de texto a un tipo de reproducción.

        Args:
            play_type_str (str): Cadena de texto que representa el tipo de reproducción.

        Returns:
            PlayType: El tipo de reproducción correspondiente a la cadena de texto.
        """
        mapping = {
            "online": PlayType.ONLINE,
            "offline": PlayType.OFFLINE
        }
        return mapping.get(play_type_str.lower(), None)
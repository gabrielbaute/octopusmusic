from enum import StrEnum
from typing import List, Optional

class PlaySource(StrEnum):
    """
    Fuente de reproducción de un track.

    Attributes:
        WEB (str): Reproducción desde la web.
        MOBILE (str): Reproducción desde un dispositivo móvil.
        DESKTOP (str): Reproducción desde una aplicación de escritorio.
        OTHER (str): Otra fuente de reproducción no especificada.
    """
    WEB = "web"
    MOBILE = "mobile"
    DESKTOP = "desktop"
    OTHER = "other"

    def __str__(self):
        return self.value
    
    def to_list(self) -> List[str]:
        return [self.value]

    @staticmethod
    def map_to_play_source(play_source_str: str) -> Optional["PlaySource"]:
        """
        Mapea una cadena de texto a una fuente de reproducción.

        Args:
            play_source_str (str): Cadena de texto que representa la fuente de reproducción.

        Returns:
            PlaySource: La fuente de reproducción correspondiente a la cadena de texto.
        """
        mapping = {
            "web": PlaySource.WEB,
            "mobile": PlaySource.MOBILE,
            "desktop": PlaySource.DESKTOP,
            "other": PlaySource.OTHER
        }
        return mapping.get(play_source_str.lower(), None)
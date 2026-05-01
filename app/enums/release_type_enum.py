from enum import StrEnum
from typing import List, Optional

class ReleaseType(StrEnum):
    """
    Tipo de lanzamiento de un álbum.

    Attributes:
        ALBUM (str): Álbum
        SINGLE (str): Sencillo
        EP (str): EP
        COMPILATION (str): Compilación
    """
    ALBUM = "album"
    SINGLE = "single"
    EP = "ep"
    COMPILATION = "compilation"

    def __str__(self):
        return self.value
    
    def to_list(self) -> List[str]:
        return [self.value]

    @staticmethod
    def map_to_release_type(release_type_str: str) -> Optional["ReleaseType"]:
        """
        Mapea una cadena de texto a un tipo de lanzamiento.

        Args:
            release_type_str (str): Cadena de texto que representa el tipo de lanzamiento.

        Returns:
            ReleaseType: El tipo de lanzamiento correspondiente a la cadena de texto.
        """
        mapping = {
            "album": ReleaseType.ALBUM,
            "single": ReleaseType.SINGLE,
            "ep": ReleaseType.EP,
            "compilation": ReleaseType.COMPILATION
        }
        return mapping.get(release_type_str.lower(), None)
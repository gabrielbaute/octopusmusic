from enum import StrEnum
from typing import List

class UserRole(StrEnum):
    """
    Enum de roles de usuario.

    Attributes:
        USER (str): Rol de usuario.
        ADMIN (str): Rol de administrador.
    """
    USER = "user"
    ADMIN = "admin"
    
    def __str__(self):
        return self.value
    
    def to_list(self) -> List[str]:
        return [self.value]
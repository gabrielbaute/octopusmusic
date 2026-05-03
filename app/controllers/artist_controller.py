import logging
from select import select
from uuid import uuid4, UUID
from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.models import ArtistSQLModel
from app.controllers.base import BaseController
from app.schemas import ArtistCreate, ArtistUpdate, ArtistResponse, ArtistMinimalResponse

class ArtistController(BaseController[ArtistSQLModel, ArtistCreate, ArtistUpdate]):
    """
    Controlador para gestionar operaciones relacionadas con artistas.
    """
    def __init__(self, session: AsyncSession):
        super().__init__(model=ArtistSQLModel, session=session)
        self.logger = logging.getLogger(__name__)

    async def create_artist(self, artis: ArtistCreate) -> ArtistResponse:
        """
        Crea un nuevo artista.

        Args:
            artis (ArtistCreate): Esquema de creación de artista.

        Returns:
            ArtistResponse: Esquema de respuesta del artista.
        """
        self.logger.info(f"Creando un nuevo artista con nombre: {artis.name}")
        new_artist = await super().create(artis)
        return ArtistResponse.model_validate(new_artist)
    
    async def get_artist_by_id(self, artist_id: UUID) -> Optional[ArtistResponse]:
        """
        Recupera un artista por su ID.

        Args:
            artist_id (UUID): Identificador único del artista.

        Returns:
            Optional[ArtistResponse]: Esquema de respuesta del artista o None si no se encuentra.
        """
        self.logger.info(f"Recuperando artista con ID: {artist_id}")
        artist = await super().get(artist_id)
        if artist:
            return ArtistResponse.model_validate(artist)
        return None
    
    async def search_artists_by_name(self, name: str) -> List[ArtistMinimalResponse]:
        """
        Busca artistas por nombre.

        Args:
            name (str): Nombre o parte del nombre del artista.

        Returns:
            List[ArtistMinimalResponse]: Lista de esquemas de respuesta mínima de artistas.
        """
        self.logger.info(f"Buscando artistas con nombre que contenga: {name}")
        statement = select(self.model).where(self.model.name.ilike(f"%{name}%"))
        result = await self.session.execute(statement)
        artists = result.scalars().all()
        return [ArtistMinimalResponse.model_validate(artist) for artist in artists]

    async def get_paginated_artists(self, skip: int = 0, limit: int = 100) -> List[ArtistResponse]:
        """
        Recupera artistas con paginación.

        Args:
            skip (int): Número de registros a saltar.
            limit (int): Número máximo de registros a devolver.

        Returns:
            List[ArtistResponse]: Lista de esquemas de respuesta de artistas.
        """
        self.logger.info(f"Recuperando artistas con paginación - Skip: {skip}, Limit: {limit}")
        artists = await super().get_multi(skip=skip, limit=limit)
        return [ArtistResponse.model_validate(artist) for artist in artists]
   
    async def update_artist(self, artist_id: UUID, artist_update: ArtistUpdate) -> Optional[ArtistResponse]:
        """
        Actualiza un artista existente.

        Args:
            artist_id (UUID): Identificador único del artista a actualizar.
            artist_update (ArtistUpdate): Esquema de actualización del artista.

        Returns:
            Optional[ArtistResponse]: Esquema de respuesta del artista actualizado o None si no se encuentra.
        """
        self.logger.info(f"Actualizando artista con ID: {artist_id}")
        updated_artist = await super().update(artist_id, artist_update)
        if updated_artist:
            return ArtistResponse.model_validate(updated_artist)
        return None
    
    async def delete_artist(self, artist_id: UUID) -> Optional[ArtistResponse]:
        """
        Elimina un artista por su ID.

        Args:
            artist_id (UUID): Identificador único del artista a eliminar.

        Returns:
            Optional[ArtistResponse]: Esquema de respuesta del artista eliminado o None si no se encuentra.
        """
        self.logger.info(f"Eliminando artista con ID: {artist_id}")
        deleted_artist = await super().remove(artist_id)
        if deleted_artist:
            return ArtistResponse.model_validate(deleted_artist)
        return None
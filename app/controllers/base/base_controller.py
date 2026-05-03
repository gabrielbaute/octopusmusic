"""
Controlador base genérico para operaciones CRUD asíncronas.
"""
from uuid import UUID
from sqlmodel import select, SQLModel
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Generic, Type, TypeVar, List, Optional, Any

ModelType = TypeVar("ModelType", bound=SQLModel)
CreateSchemaType = TypeVar("CreateSchemaType")
UpdateSchemaType = TypeVar("UpdateSchemaType")

class BaseController(Generic[ModelType, CreateSchemaType, UpdateSchemaType]):
    """
    Provee una implementación base para interactuar con la base de datos.
    """

    def __init__(self, model: Type[ModelType], session: AsyncSession):
        """
        Inicializa el controlador con un modelo específico.

        Args:
            model (Type[ModelType]): El modelo de SQLModel asociado.
            session (AsyncSession): Sesión de base de datos.
        """
        self.model = model
        self.session = session

    async def _commit_or_rollback(self):
        """
        Intenta hacer commit de la sesión, y en caso de error, hace rollback.
        """
        try:
            await self.session.commit()
        except Exception:
            await self.session.rollback()
            raise

    async def get(self, id: UUID) -> Optional[ModelType]:
        """
        Recupera un registro por su ID.

        Args:
            id (UUID): Identificador único.

        Returns:
            Optional[ModelType]: El objeto encontrado o None.
        """
        statement = select(self.model).where(self.model.id == id)
        result = await self.session.execute(statement)
        return result.scalar_one_or_none()

    async def get_multi(
        self, skip: int = 0, limit: int = 100
    ) -> List[ModelType]:
        """
        Recupera múltiples registros con paginación.

        Args:
            skip (int): Registros a saltar.
            limit (int): Máximo de registros a devolver.

        Returns:
            List[ModelType]: Lista de objetos.
        """
        statement = select(self.model).offset(skip).limit(limit)
        result = await self.session.execute(statement)
        return result.scalars().all()

    async def create(self, obj_in: CreateSchemaType) -> ModelType:
        """
        Crea un nuevo registro a partir de un esquema de creación.

        Args:
            obj_in (CreateSchemaType): Datos validados de entrada.

        Returns:
            ModelType: El objeto creado y persistido.
        """
        obj_data = obj_in.model_dump()
        db_obj = self.model(**obj_data)
        
        self.session.add(db_obj)
        await self._commit_or_rollback()
        await self.session.refresh(db_obj)
        return db_obj

    async def update(
        self, 
        db_obj: ModelType, 
        obj_in: UpdateSchemaType | dict[str, Any]
    ) -> ModelType:
        """
        Actualiza un registro existente.

        Args:
            db_obj (ModelType): El objeto actual en la DB.
            obj_in (UpdateSchemaType): Nuevos datos.

        Returns:
            ModelType: El objeto actualizado.
        """
        update_data = obj_in if isinstance(obj_in, dict) else obj_in.model_dump(exclude_unset=True)
        
        for field in update_data:
            if hasattr(db_obj, field):
                setattr(db_obj, field, update_data[field])

        self.session.add(db_obj)
        await self._commit_or_rollback()
        await self.session.refresh(db_obj)
        return db_obj

    async def remove(self, id: UUID) -> Optional[ModelType]:
        """
        Elimina un registro de la base de datos.

        Args:
            id (UUID): ID del registro.

        Returns:
            Optional[ModelType]: El objeto eliminado.
        """
        obj = await self.get(id)
        if obj:
            await self.session.delete(obj)
            await self._commit_or_rollback()
        return obj
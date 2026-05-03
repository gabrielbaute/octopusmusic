"""
Controlador base para tablas con clave primaria compuesta.
"""
from uuid import UUID
from sqlmodel import select, SQLModel, and_
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Generic, Type, TypeVar, Optional, List, Any, Union

ModelType = TypeVar("ModelType", bound=SQLModel)
CreateSchemaType = TypeVar("CreateSchemaType")
UpdateSchemaType = TypeVar("UpdateSchemaType")

class BaseCompositeController(Generic[ModelType, CreateSchemaType, UpdateSchemaType]):
    """
    Maneja la persistencia para tablas de asociación con PKs compuestas de forma genérica.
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

    async def get_by_ids(self, **kwargs: UUID) -> Optional[ModelType]:
        """
        Busca un registro único usando cualquier combinación de IDs.
        Ejemplo: await controller.get_by_ids(db, artist_id=..., track_id=...)

        Args:
            **kwargs (UUID): Claves y valores de los IDs para filtrar (ej. artist_id, track_id).
        
        Returns:
            Optional[ModelType]: El registro encontrado o None si no existe.
        """
        filters = [getattr(self.model, key) == value for key, value in kwargs.items()]
        
        statement = select(self.model).where(and_(*filters))
        result = await self.session.execute(statement)
        return result.scalar_one_or_none()

    async def get_multi_by_id(
                self, skip: int = 0, limit: int = 100, **kwargs: UUID
    ) -> List[ModelType]:
        """
        Recupera todos los registros que coincidan con un ID específico (ej. todos los artistas de un track).
        Ejemplo: await controller.get_multi_by_id(db, track_id=...)

        Args:
            skip (int): Registros a saltar.
            limit (int): Máximo de registros a devolver.
            **kwargs (UUID): Claves y valores de los IDs para filtrar (ej. track_id).
        
        Returns:
            List[ModelType]: Lista de registros encontrados.
        """
        filters = [getattr(self.model, key) == value for key, value in kwargs.items()]
        
        statement = select(self.model).where(and_(*filters)).offset(skip).limit(limit)
        result = await self.session.execute(statement)
        return result.scalars().all()

    async def create(self, obj_in: CreateSchemaType) -> ModelType:
        """
        Crea un registro de asociación.

        Args:
            obj_in (CreateSchemaType): Datos validados de entrada.
        
        Returns:
            ModelType: El objeto creado en la base de datos.
        """
        obj_data = obj_in.model_dump()
        db_obj = self.model(**obj_data)
        
        self.session.add(db_obj)
        await self.session.commit()
        await self.session.refresh(db_obj)
        return db_obj

    async def update(
        self, 
        db_obj: ModelType, 
        obj_in: Union[UpdateSchemaType, dict[str, Any]]
    ) -> ModelType:
        """
        Actualiza campos adicionales en la tabla de asociación (si existen, como 'order' o 'role').

        Args:
            db_obj (ModelType): El objeto actual en la base de datos.
            obj_in (Union[UpdateSchemaType, dict[str, Any]]): Datos de actualización, puede ser un esquema o un dict.
        
        Returns:
            ModelType: El objeto actualizado.
        """
        update_data = obj_in if isinstance(obj_in, dict) else obj_in.model_dump(exclude_unset=True)
        for field in update_data:
            if hasattr(db_obj, field):
                setattr(db_obj, field, update_data[field])
        
        self.session.add(db_obj)
        await self.session.commit()
        await self.session.refresh(db_obj)
        return db_obj

    async def remove(self, **kwargs: UUID) -> bool:
        """
        Elimina una relación específica.

        Args:
            **kwargs (UUID): Claves y valores de los IDs para identificar el registro a eliminar (ej. artist_id=..., track_id=...).
        
        Returns:
            bool: True si la eliminación fue exitosa, False en caso contrario.
        """
        obj = await self.get_by_ids(**kwargs)
        if obj:
            await self.session.delete(obj)
            await self.session.commit()
            return True
        return False	
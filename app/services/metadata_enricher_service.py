import json
import logging
from pathlib import Path
from typing import Optional

from app.models import AlbumMetadata
from app.services.music_brainz_api_service import MusicBrainzService

class MetadataEnricherService:
    def __init__(self, mb_service: MusicBrainzService):
        self.mb_service = mb_service
        self.logger = logging.getLogger(self.__class__.__name__)

    def _save_json_data(self, album: AlbumMetadata, json_path: Path) -> bool:
        """
        Escribe la metadata recolectada de un album en un archivo json que se guarda dentro de la carpeta del album.

        Args:
            album (AlbumMetadata): Objeto de metadatos del album.
            json_path (Path): Ruta al archivo json.

        Returns:
            bool: True si la escritura fue exitosa, False en caso contrario.
        """
        try:
            with open(json_path, 'w', encoding='utf-8') as f:
                self.logger.info(f"Escribiendo archivo JSON en {json_path.parent}")
                json.dump(album.model_dump(mode='json'), f, indent=4)
                return True
        except Exception as e:
            self.logger.error(f"Error al escribir archivo JSON: {e}")
            return False

    def _load_json_data(self, album_dir: Path) -> Optional[AlbumMetadata]:
        """
        Carga la metadata leída desde el archivo JSON en el directorio del album.

        Args:
            album_dir (Path): Ruta al directorio del álbum.

        Returns:
            Optional[AlbumMetadata]: Objeto de metadatos del álbum. None en caso de error.
        
        Raises:
            FileNotFoundError: Si no se encuentra el archivo JSON.
        """
        json_path: Path = album_dir / "metadata.json"

        if not json_path.exists():
            raise FileNotFoundError(f"No se encontró el archivo JSON en {album_dir}")

        try:
            with open(json_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return AlbumMetadata(**data)
        except Exception as e:
            self.logger.error(f"Error al leer archivo JSON: {e}")
            return None

    async def enrich_album_json(self, album_dir: Path):
        """
        Busca un archivo de metadata.json en el directorio suministrado y trata de enriquecerlo con metadatos desde MusicBrainz.

        Args:
            album_dir (Path): Ruta al directorio del álbum.
        """
        json_path: Path = album_dir / "metadata.json"

        # 1. Leer el JSON actual y convertirlo a modelo Pydantic
        album = self._load_json_data(album_dir)

        # Si ya está verificado o ya tiene MBIDs, podemos saltarlo o forzarlo
        if album.mbid_group and album.verified:
            return 

        # 2. Buscar en MusicBrainz usando los datos del JSON
        # Usamos el primer artista del álbum para la búsqueda
        artist_name = album.artists[0].name if album.artists else "Unknown"
        self.logger.info(f"Enriqueciendo: {artist_name} - {album.title}...")

        mb_data = await self.mb_service.search_release_group(artist_name, album.title)
        
        if mb_data:
            # 3. Extraer y validar con tu nuevo método
            enriched_info = self.mb_service.extract_metadata_from_mb(mb_data)
            
            # 4. Actualizar el modelo Pydantic
            album.mbid_group = enriched_info["mbid_group"]
            album.mbid_release = enriched_info["mbid_release"]
            
            # Actualizar MBIDs de artistas si coinciden los nombres
            for artist in album.artists:
                if artist.name.lower() == enriched_info["artist_name"].lower():
                    artist.mbid = enriched_info["artist_mbid"]

            # Si el JSON no tiene género y MB sí, lo agregamos
            if not album.genre and enriched_info["genres"]:
                album.genre = enriched_info["genres"][0]

            # 5. (Opcional) Obtener los tracks oficiales para validación
            if album.mbid_release:
                official_tracks = await self.mb_service.get_release_tracks(album.mbid_release)
                # Aquí podrías comparar album.tracks con official_tracks
                # Por ahora, marquemos que fue enriquecido
                album.verified = True 

            # 6. Guardar el JSON actualizado
            self._save_json_data(album, json_path)
            
            self.logger.info(f"✓ {album.title} actualizado correctamente.")
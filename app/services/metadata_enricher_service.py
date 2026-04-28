import json
import logging
from uuid import UUID
from pathlib import Path
from typing import Optional, Dict, List, Any

from app.enums.release_type_enum import ReleaseType
from app.models import AlbumMetadata, TrackMetadata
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

    def _validate_tracks(self, local_tracks: List[TrackMetadata], official_tracks: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Valida y empareja tracks locales con oficiales para obtener MBIDs y corregir disc_numbers.

        Args:
            local_tracks (List[TrackMetadata]): Lista de tracks locales.
            official_tracks (List[Dict[str, Any]]): Lista de tracks oficiales.

        Returns:
            Dict[str, Any]: Un diccionario con los resultados de la validación.
        """
        # Mapeamos por posición
        official_map = {int(t["position"]): t for t in official_tracks}
        
        results = {
            "is_perfect": True,
            "matches": {}, 
            "errors": []
        }

        found_positions = set()

        for local in local_tracks:
            l_pos = local.track_number[0]
            
            if l_pos in official_map:
                official = official_map[l_pos]
                
                # 1. Extraer el UUID limpio de 'recording_id'
                raw_id = official.get("recording_id", "")
                clean_id = str(raw_id).replace('UUID("', '').replace('")', '') if raw_id else None
                
                # 2. Comparar duración (MB viene en milisegundos)
                mb_dur = (official.get("length") or 0) / 1000
                diff = abs(local.duration - mb_dur)
                
                # Un margen un poco más amplio por si acaso
                if diff <= 15: 
                    found_positions.add(l_pos)
                    results["matches"][l_pos] = {
                        "recording_id": UUID(clean_id),
                        "disc_number": official.get("disc_number", 1) 
                    }
                else:
                    results["errors"].append(f"Track {l_pos}: Diferencia de duración excesiva ({round(diff, 2)}s)")
                    results["is_perfect"] = False
            else:
                results["errors"].append(f"Posición {l_pos} no encontrada en MusicBrainz")
                results["is_perfect"] = False

        # Verificar si falta algún track oficial
        for pos in official_map:
            if pos not in found_positions:
                results["is_perfect"] = False
                results["errors"].append(f"Track oficial {pos} no encontrado en archivos locales")

        # Log de errores centralizado
        if results["errors"]:
            for err in results["errors"]:
                self.logger.warning(f"  ⚠ {err}")

        return results

    async def enrich_album_json(self, album_dir: Path):
        """
        Busca un archivo de metadata.json en el directorio suministrado y trata de enriquecerlo con metadatos desde MusicBrainz.

        Args:
            album_dir (Path): Ruta al directorio del álbum.
        """
        json_path: Path = album_dir / "metadata.json"
        album = self._load_json_data(album_dir)

        if not album or (album.mbid_group and album.verified):
            return 

        artist_name = album.artists[0].name if album.artists else "Unknown"
        self.logger.info(f"Enriqueciendo: {artist_name} - {album.title}...")

        mb_data = await self.mb_service.search_release_group(artist_name, album.title)
        
        if mb_data:
            enriched_info = self.mb_service.extract_metadata_from_mb(mb_data)
            album.mbid_group = enriched_info["mbid_group"]
            album.mbid_release = enriched_info["mbid_release"]
            album.release_type = ReleaseType.map_to_release_type(enriched_info["type"])

            if album.mbid_release:
                official_tracks = await self.mb_service.get_release_tracks(album.mbid_release)
                if official_tracks:
                    validation = self._validate_tracks(album.tracks, official_tracks)
                                    
                    for local_track in album.tracks:
                        l_pos = local_track.track_number[0]
                        if l_pos in validation["matches"]:
                            match_data = validation["matches"][l_pos]
                            # Asignamos el ID de MusicBrainz al track
                            local_track.id = match_data["recording_id"]
                            # Corregimos el disc_number (manteniendo el formato tupla)
                            real_disc = match_data["disc_number"]
                            local_track.disc_number = (real_disc, real_disc) # O el total si lo tuvieras

                    album.verified = validation["is_perfect"]
                    if album.verified:
                        self.logger.info(f"✓ {album.title} verificado e ID's de tracks asignados.")

            self._save_json_data(album, json_path)
            
            self.logger.info(f"✓ {album.title} actualizado correctamente.")
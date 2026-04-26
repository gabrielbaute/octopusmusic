import httpx
import asyncio
import logging
from uuid import UUID
from typing import Optional, Dict, List, Any

class MusicBrainzService:
    """
    Servicio asíncrono para interactuar con la API de MusicBrainz.
    """
    BASE_URL = "https://musicbrainz.org/ws/2"
    
    def __init__(self, app_name: str, version: str, contact: str):
        """
        Servicio asíncrono para interactuar con la API de MusicBrainz.

        Args:
            app_name (str): Nombre de la aplicación.
            version (str): Versión de la aplicación.
            contact (str): Dirección de contacto de la aplicación.
        """
        self.logger = logging.getLogger(self.__class__.__name__)
        self.headers = {
            "User-Agent": f"{app_name}/{version} ( {contact} )",
            "Accept": "application/json"
        }
        self.client = httpx.AsyncClient(headers=self.headers, timeout=10.0)

    def _safe_uuid(self, uuid_str: Optional[str]) -> Optional[UUID]:
        """
        Helper para sanitizar un UUID.

        Args:
            uuid_str (Optional[str]): UUID en str de respuesta de la API

        Returns:
            Optional[UUID]: el UUID, o None en caso de error.
        """
        try:
            return UUID(uuid_str) if uuid_str else None
        except (ValueError, TypeError):
            return None

    async def search_release_group(self, artist_name: str, album_title: str) -> Optional[Dict[str, Any]]:
        """
        Busca un 'release-group' usando la sintaxis de búsqueda de MusicBrainz.

        Args:
            artist_name (str): Nombre del artista.
            album_title (str): Título del álbum.
        
        Returns:
            Optional[Dict[str, Any]]: Respuesta de la API de MusicBrainz. None en caso de error.
        """
        await asyncio.sleep(1.1)  # Respeto estricto al rate limit (1 seg + margen)
        
        clean_artist = artist_name.replace('"', '')
        clean_album = album_title.replace('"', '')
        
        query = f'artistname:"{clean_artist}" AND releasegroup:"{clean_album}"'
        
        params = {
            "query": query,
            "fmt": "json"
        }
        
        try:
            response = await self.client.get(f"{self.BASE_URL}/release-group", params=params)
            
            self.logger.debug(f"URL consultada: {response.url}")
            
            if response.status_code == 200:
                data = response.json()
                groups = data.get("release-groups", [])
                if groups:
                    return groups[0]
            else:
                self.logger.error(f"Error API: {response.status_code}")
                
            return None
        
        except httpx.ConnectError as e:
            self.logger.error(f"Error de conexión: {e}")
            return None

        except Exception as e:
            self.logger.error(f"Fallo inesperado en la comunicación con MusicBrainz: {e}")
            return None

    async def close(self):
        await self.client.aclose()

    def extract_metadata_from_mb(self, data: dict) -> Dict[str, Any]:
        """
        Parsea los ID's de MB y otras metadatas desde la consulta de un album.
        
        Args:
            data (dict): Respuesta de la API de MusicBrainz.
        
        Returns:
            Dict[str, Any]: Un diccionario con los ID's y metadatas extraídas.
        """
        # Extraemos IDs asegurando el tipo UUID
        mbid_group = self._safe_uuid(data.get("id"))
        
        releases = data.get("releases", [])
        mbid_release = self._safe_uuid(releases[0].get("id")) if releases else None
        
        artist_credits = data.get("artist-credit", [])
        main_artist = artist_credits[0].get("artist", {}) if artist_credits else {}
        
        return {
            "mbid_group": mbid_group,
            "mbid_release": mbid_release,
            "artist_mbid": self._safe_uuid(main_artist.get("id")),
            "artist_name": main_artist.get("name"),
            "genres": [tag["name"] for tag in data.get("tags", [])],
            "type": data.get("primary-type")
        }

    async def get_release_tracks(self, mbid_release: UUID) -> List[Dict[str, Any]]:
        """
        Obtiene la lista de canciones oficial de una edición específica.

        Args:
            mbid_release (UUID): UUID de la edición.

        Returns:
            List[Dict[str, Any]]: Lista de canciones.
        """
        await asyncio.sleep(1.1)
        
        url = f"{self.BASE_URL}/release/{mbid_release}"
        params = {"inc": "recordings", "fmt": "json"}
        
        try:
            response = await self.client.get(url, params=params)
            if response.status_code == 200:
                data = response.json()
                media = data.get("media", [])
                
                tracks_oficiales = []
                for disc in media:
                    for track in disc.get("tracks", []):
                        tracks_oficiales.append({
                            "position": track.get("position"),
                            "title": track.get("title"),
                            "recording_id": UUID(track["recording"]["id"]),
                            "length": track.get("length") # Duración en ms
                        })
                return tracks_oficiales
        except Exception as e:
            self.logger.error(f"Error obteniendo tracks: {e}")
        return []
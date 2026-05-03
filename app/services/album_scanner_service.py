import re
import json
import logging
from pathlib import Path
from mutagen.mp4 import MP4
from mutagen.mp3 import MP3
from mutagen.id3 import ID3
from typing import List, Union, Optional, Tuple

from app.enums.format_enum import Format
from app.enums.role_artist_enum import RoleArtist
from app.models import AlbumMetadata, ArtistMetadata, TrackMetadata

class AlbumScannerService:
    """
    Escaner de álbumes. Genera archivos json con metadata de cada album.
    """
    def __init__(self, root_path: Union[str, Path]):
        """
        Inicializa el servicio con la ruta raíz donde se encuentran los artistas y álbumes.
        
        Args:
            root_path (Union[str, Path]): Ruta raíz donde se encuentran los artistas y álbumes.
        
        Attributes:
            logger (logging.Logger): Logger para el servicio.
            root_path (Path): Ruta raíz.
            exclude_path (Path): Directorio a excluir.
        """
        self.logger = logging.getLogger(self.__class__.__name__)
        self.root_path = Path(root_path)
        self.exclude_path = Path('M:/$RECYCLE.BIN')
    
    def _get_all_artist_folders(self) -> Optional[List[Path]]:
        """
        Devuelve una lista con todos los directorios de primer nivel dentro de root_path. Excluye el RECYCLE.BIN.

        Returns:
            Optional[List[Path]]: Lista de directorios de artistas. None en caso de fallar al leer el directorio.
        """
        self.logger.info("Iterando sobre directorio base para obtener carpetas de artistas...")
        try:
            artist_dirs = [f for f in self.root_path.iterdir() if f.is_dir()]
            
            if self.exclude_path.exists():
                self.logger.debug(f"Retirnado {self.exclude_path.name} del listado de artistas.")
                artist_dirs.remove(self.exclude_path)
            
            self.logger.info(f"Directorios de artistas encontrados: {len(artist_dirs)}")
            return artist_dirs
        except Exception as e:
            self.logger.error(f"Error al obtener directorios de artistas: {e}")
            return None
    
    def _get_albums_directories(self, artist_dir: Path) -> Optional[List[Path]]:
        """
        Obtiene la lista de subdirectorios (albums) de un artista.

        Args:
            artist_dir (Path): Ruta del directorio del artista.
        
        Returns:
            Optional[List[Path]]: Lista de directorios de álbumes. None en caso de error.
        """
        self.logger.info(f"Analizando directorio de artista: {artist_dir.name}")
        try:
            album_dirs = [f for f in artist_dir.iterdir() if f.is_dir()]
            self.logger.info(f"Directorios de álbumes encontrados: {len(album_dirs)}")
            return album_dirs
        except Exception as e:
            self.logger.error(f"Error al obtener directorios de álbumes: {e}")
            return None

    def _get_id3_text(self, frame_id: str, audio: MP3) -> List[str]:
        """
        Helper para extraer texto de marcos ID3.

        Args:
            frame_id (str): ID del marco a extraer.
            audio (MP3): Objeto de audio MP3.

        Returns:
            List[str]: Lista de textos extraídos.
        """
        frame = audio.tags.getall(frame_id)
        if not frame:
            return []
        # ID3 puede tener múltiples valores en un mismo marco o múltiples marcos
        results = []
        for f in frame:
            results.extend(f.text)
        return results

    def _read_mp3_tags(self, file_path: Path) -> Optional[TrackMetadata]:
        """
        Lee un archivo de audio .mp3 y obtiene sus metadatos ID3.

        Args:
            file_path (Path): Ruta al archivo .mp3.

        Returns:
            Optional[TrackMetadata]: Objeto de metadatos del track. None en caso de error.
        """
        try:
            audio = MP3(file_path, ID3=ID3)

            # En ID3, los géneros a veces vienen como '(13)Pop' o 'Pop;Rock'
            raw_genres = self._get_id3_text("TCON", audio)
            raw_artists = self._get_id3_text("TPE1", audio) # Artista del track
            raw_album_artists = self._get_id3_text("TPE2", audio) # Artista del álbum
            
            # El año puede estar en TDRC (Recording time) o TYER (Year, en ID3v2.3)
            year_text = self._get_id3_text("TDRC", audio) or self._get_id3_text("TYER", audio)
            year = int(str(year_text[0])[:4]) if year_text else 0

            # Track number (TRCK) suele ser "1/12"
            trkn_text = self._get_id3_text("TRCK", audio)
            track_num = (0, 0)
            if trkn_text:
                parts = trkn_text[0].split('/')
                track_num = (int(parts[0]), int(parts[1])) if len(parts) > 1 else (int(parts[0]), 0)

            # Disc number (TPOS) suele ser "1/2"
            disc_text = self._get_id3_text("TPOS", audio)
            disc_num = (1, 1)
            if disc_text:
                parts = disc_text[0].split('/')
                disc_num = (int(parts[0]), int(parts[1])) if len(parts) > 1 else (int(parts[0]), 0)

            return TrackMetadata(
                track_title=self._get_id3_text("TIT2", audio)[0] if self._get_id3_text("TIT2", audio) else file_path.stem,
                album=self._get_id3_text("TALB", audio)[0] if self._get_id3_text("TALB", audio) else "Unknown Album",
                artists=self._split_metadata_list(raw_artists),
                album_artists=self._split_metadata_list(raw_album_artists),
                genres=self._split_metadata_list(raw_genres),
                year=year,
                track_number=track_num,
                disc_number=disc_num,
                duration=float(audio.info.length),
                file_name=file_path.name,
                file_size=file_path.stat().st_size
            )
        except Exception as e:
            self.logger.error(f"Error leyendo MP3 {file_path.name}: {e}")
            return None

    def _read_m4a_tags(self, file_path: Path) -> Optional[TrackMetadata]:
        """
        Lee un archivo de audio .m4a y obtiene sus metadatos etiquetados.

        Args:
            file_path (Path): Ruta al archivo .m4a.

        Returns
            Optional[TrackMetadata]: Objeto de metadatos del track. None en caso de error.
        """
        try:
            audio = MP4(file_path)
            duration_secs = getattr(audio.info, 'length', 0.0)
            get_tag = lambda key: audio.get(key, [None])[0]

            raw_genres = audio.get("\u00a9gen", [])
            raw_artists = audio.get("\u00a9ART", [])
            raw_album_artists = audio.get("aART", [])

            return TrackMetadata(
                track_title=get_tag("\xa9nam") or file_path.stem,
                album=get_tag("\u00a9alb") or "Unknown Album",
                artists=self._split_metadata_list(raw_artists),
                album_artists=self._split_metadata_list(raw_album_artists),
                genres=self._split_metadata_list(raw_genres),
                year=int(str(get_tag("\u00a9day"))[:4]) if get_tag("\u00a9day") else 0,
                track_number=audio.get('trkn', [(0, 0)])[0],
                disc_number=audio.get('disk', [(0, 0)])[0],
                duration=duration_secs,
                file_name=file_path.name,
                file_size=file_path.stat().st_size
            )
        except Exception as e:
            self.logger.error(f"Error leyendo metadatos de {file_path.name}: {e}")
            return None  

    def _split_metadata_list(self, raw_tags: List[str]) -> List[str]:
        """
        Toma una lista de tags crudos y los divide si contienen separadores comunes, eliminando duplicados y espacios en blanco.

        Args:
            raw_tags (List[str]): Lista de tags crudos.

        Returns:
            List[str]: Lista de tags procesados.
        """
        if not raw_tags:
            return []
        
        delimiters = r'[;/\\]' # Soporta ; / y \
        processed_list = []
        
        for item in raw_tags:
            # Dividir por delimitadores y limpiar espacios
            parts = re.split(delimiters, item)
            processed_list.extend([p.strip() for p in parts if p.strip()])
        
        # Eliminar duplicados manteniendo el orden
        return list(dict.fromkeys(processed_list))

    def _analyze_album_tracks(self, album_dir: Path) -> List[TrackMetadata]:
        """
        Analiza el directorio de un album y encuentra todos los tracks m4a.

        Args:
            album_dir (Path): Ruta al directorio del album.

        Returns:
            List[TrackMetadata]: Lista de metadatos de tracks. Una lista vacía en caso de no encontrar tracks.
        """
        self.logger.info(f"Analizando álbum: {album_dir.name}")
        tracks: List[TrackMetadata] = []
        
        readers = {
                Format.M4A.sufix(): self._read_m4a_tags,
                Format.MP3.sufix(): self._read_mp3_tags,
                # Format.FLAC.sufix(): self._read_flac_tags, #TODO
            }
        
        for file in album_dir.iterdir():
                suffix = file.suffix.lower()
                if suffix in readers:
                    track_metadata = readers[suffix](file)
                    if track_metadata:
                        tracks.append(track_metadata)
            
        # Es vital ordenar los tracks por número de disco y luego número de pista
        tracks.sort(key=lambda x: (x.disc_number or (0,0), x.track_number))
        return tracks
    
    def _get_artist_metadata(self, artist_dir: Path) -> Optional[ArtistMetadata]:
        """
        Obtiene la metadata de un artista.

        Args:
            artist_dir (Path): Ruta al directorio del artista.

        Returns:
            Optional[ArtistMetadata]: Objeto de metadatos del artista. None en caso de error.
        """
        artist_name = artist_dir.name
        self.logger.info(f"Analizando artista: {artist_name}")
        try:
            artist_metadata = ArtistMetadata(
                name=str(artist_name),
                role=RoleArtist.ALBUM_ARTIST
            )
            return artist_metadata
        except Exception as e:
            self.logger.error(f"Error al obtener metadatos del artista: {e}")
            return None

    def _scan_album_directory(self, album_dir: Path) -> Tuple[Optional[int], Optional[str], List[TrackMetadata]]:
        """
        Escanea el directorio de un album

        Args:
            album_dir (Path): Ruta al directorio del album.

        Returns:
            Tuple[Optional[int], Optional[str], List[TrackMetadata]]: Tupla que contiene el año del disco, el nombre del disco y una lista de metadatos de todos tracks encontrados en el album.
        """
        metadata_file: Path = album_dir / "metadata.json"
        if metadata_file.exists():
            self.logger.info(f"Album ya procesado: {album_dir.name}")
            return None, None, []
        
        tracks = self._analyze_album_tracks(album_dir)
        if not tracks:
            return None, None, []

        # Tomamos la metadata del primer track como referencia para el álbum
        reference = tracks[0]
        album_title = reference.album
        album_year = reference.year
    
        # El nombre de la carpeta lo usamos solo como "fallback" o para logs
        self.logger.debug(f"Metadata extraída de tags: {album_title} ({album_year})")
        
        return album_year, album_title, tracks

    def _extract_unique_artists(self, tracks: List[TrackMetadata]) -> List[ArtistMetadata]:
        """
        Recopila todos los artistas únicos que aparecen como 'album_artists' en los tracks para el encabezado del álbum.
        
        Args:
            tracks (List[TrackMetadata]): Lista de metadatos de tracks.

        Returns:
            List[ArtistMetadata]: Lista de metadatos de artistas únicos.
        """
        seen_mbids = set()
        unique_artists = []
        
        for track in tracks:
            for artist_name in track.album_artists:
                # Aquí podrías implementar una lógica para separar "AJR; Jon Bellion" 
                # si Mutagen no lo hizo automáticamente.
                if artist_name not in seen_mbids:
                    unique_artists.append(ArtistMetadata(
                        name=artist_name,
                        role=RoleArtist.ALBUM_ARTIST
                    ))
                    seen_mbids.add(artist_name)
        return unique_artists

    def _write_json(self, album_metadata: AlbumMetadata, output_path: Path) -> bool:
        """
        Escribe la metadata recolectada de un album en un archivo json que se guarda dentro de la carpeta del album.

        Args:
            album_metadata (AlbumMetadata): Objeto de metadatos del album.
            output_path (Path): Ruta al archivo json.

        Returns:
            bool: True si la escritura fue exitosa, False en caso contrario.
        """
        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(album_metadata.model_dump(mode='json'), f, indent=4)
            return True
        except Exception as e:
            self.logger.error(f"Error al escribir archivo JSON: {e}")
            return False        

    def scan_artist_directory(self, artist_dir: Path) -> List[AlbumMetadata]:
        """
        Escabea el directorio de un artista y obtiene la metadata de los albums y tracks.
        Así mismo, también escribe el archivo json.

        Args:
            artist_dir (Path): Ruta al directorio del artista.

        Returns:
            List[AlbumMetadata]: Lista de metadatos de albums.
        """
        albums_directories = self._get_albums_directories(artist_dir)
        albums: List[AlbumMetadata] = []

        if albums_directories:
            for album_dir in albums_directories:
                album_year, album_title, tracks = self._scan_album_directory(album_dir)
                artis_metadata = self._extract_unique_artists(tracks)
                
                if not album_title and album_year and tracks:
                    self.logger.warning(f"No se pudo extraer título del álbum para {album_dir.name}, usando nombre de carpeta como fallback.")
                    pass

                try:
                    album_metadata = AlbumMetadata(
                        title=album_title,
                        release_year=album_year,
                        artists=artis_metadata,
                        tracks=tracks,
                        verified=False
                    )
                    albums.append(album_metadata)
                    self._write_json(album_metadata, album_dir / "metadata.json")
                except Exception as e:
                    self.logger.error(f"Error al procesar album {album_title}: {e}")
                    pass
        return albums
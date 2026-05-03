# OctopusMusic

**OctopusMusic** es un servidor y proveedor de música en streaming, centrado en ser minimalista, mantenible y escalable a largo plazo. Está basado 100% en python y con el objetivo de ejecutarse en entornos multiplataforma (Linux, Windows, Mac, Docker, etc).

## Motivación
Durante 3 años estuve usando Jellyfin como mi servidor de música por defecto para poder escuchar mi propia bibilioteca de música mediante streaming, luego de la actualización 10.11.x, el streaming de grandes bibliotecas de música empezó a dar muchos errores y a ser insostenible en Jellyfin por el tema de, al parecer, la gestión de la base de datos. Jellyfin es un servidor de medios en general, no solo de música, así que su base de datos realiza las consultas teniendo en cuenta que sirve muchos tipos de medios. Esto, por algúna razón que aún no comprendo, causó muchos problemas y respuestas lentas o la ausencia de respuesta a escaneos de bibliotecas grandes (la mía era de unos 32k tracks).

Por ese motivo, empecé a probar con otros servicios como Swingmusic o Nacidrome, pero ninguno de ellos me satisfacía en realidad (con todo y sus fallas, siento que Jellyfin era muy superior en experiencia de usuario, solo quizás igualado por Swingmusic). Navidrome tiene una velocidad y rendimiento excelentes, pero es realmente muy limitada en sus interfaces (a pesar de que existen una gran variedad).

Al mismo tiempo, este proyecto es mi forma de aprender, de estudiar cómo crear y organizar proyectos complejos y más amplios, aún cuando mi objetivo es ser minimalista.

## Funcionamiento y roadmap planeado
Decidí que era el momento de crear mi propio servicio de streaming. ¿Por donde empezar? Analizando Navidrome y Swingmusic (que al estar en python, pude entender mejor su funcionamiento), entendí que debía organizar el flujo de trabajo en dos sentidos: primero, el escaneo de la biblioteca de medios, luego la búsqueda de la metadata.

### Escaneo y estructura de la biblioteca
Una cosa que noté es que hay dos grandes caminos: o nos basamos solo en la metadata/tags de los archivos (y centramos todo en la base de datos), o confiamos en la estructura del directorio. Los que solemos descargar y almacenar música prestamos especial atención al orden y distribución de los archivos, así que decidí que, si bien vamos a prestar especial interés a los metadatos de los archivos, la verdad última la tendrá siempre el directorio y su etructura:
```plaintex
artist_folder:
    - album_folder (year_of_album):
        - metadata.json
        - trakc_1.m4a
        - track_2.m4a
        - ...
    - album_folder (year_of_album):
        - metadata.json
        - trakc_1.m4a
        - track_2.m4a
        - ...
    - metadata.json
```
Así que el objetivo es escanear la biblioteca entera una unica vez (o solo de vez en cuando, no a cada petición o búsqueda que se realice), toda la metadata se copia en un archivo `metadata.json` y luego la información se pasa de allí a la base de datos para consultas rápidas, el archivo `metadata.json` es la verdad del directorio, almecará todos los tags que se hayan encontrado, y si actualizamos con lastfm o musicbrainz, se actualiza el `metadata.json`, el archivo original de audio no debe ser tocado nunca.

### Metadata
Como bien indicamos, la metadata de los archivos no siempre es fiel (yo baso mucha música de youtube, donde la metadata es casi inexistente), he empleado herramientas como MusicBbrainz Picard y el resultado ha sido caótico, ya que la organzación de metadata de música no es estándar, y un mismo album tiene muchas ediciones, he terminado dañando la metadata de miles de pistas por querer hacer un uso masivo de la herramienta. Pero en este caso fue mi culpa por no entender el estado de la organización de la metadata en el mundo de la música actualmente.

Es por ello que se concibió la solución del archivo `metadata.json`. Hasta ahora, se ha construido un pequeño servicio de conexión a la API de MusicBrainz para traer la metadata que pueda faltar (o corregir la existente) de los tracks de un disco, pero para evitar afectar de forma permanente al archivo de musica original, toda operación del servicio de metadata se realizará siempre sobre el archivo `metadata.json`, de esta forma siempre podemos volver al estado base de nuestro track o tener un "punto de salvado".

De momento, solo he construido el servicio para MusicBrainz, pero el uso de otras API's como LastFM o Deezer está sobre la mesa y serían grandes aportes.

## Estado Actual
En este momento, el proyecto aún no llega a la fase API, aún falta por organizar los controladores que escriben la base de datos y el servicio de streaming que integra todo.

### Roadmap
- [x] Enums y estados
- [x] Configuración general
- [x] Servicio de escaneo de archivos locales
- [x] Servicio de obtención de metadata de tracks y album desde MusicBrainz
- [x] Modelos de base de datos
- [x] DatabaseManager asíncrono para gestión eficiente de la base de datos (SQLite3)
- [x] Controladores base abstractos para reutilizar por futuros controladores
- [ ] Controladores de Artista(este listo), Album, Track, Usuario, Scrobbles, dispositivos, etc.
- [ ] Servicios de Actualización y Reproducción, cuenta y autenticacion, etc.
- [ ] Servicio de Scrobbling y recolección de metadatos (conexión con LastFM? Me gustaría)
- [ ] Servicio de transcodificación si es requerido por el cliente.
- [ ] API
- [ ] Interfaz gráfica (en Vue, TS)
- [ ] Generación de binarios para instalar en windows (Nuitka), con apptry.
- [ ] Dockerización
- [ ] App Android (sí quiero y puedo, pero ajá, poco a poco que si no me muero)
# Guía del proyecto

Fábrica de videos animados para YouTube: todo se dibuja con código (Canvas 2D), se pinta cuadro por cuadro y se junta con ffmpeg. Empezó con el canal **Mapo Enseña** y ahora sirve de base para canales nuevos. Responde siempre en español, claro y breve.

## Reglas para todos los canales
- **Mismo estilo visual** que Mapo: contorno crema y tinta, colores vivos, letra Lilita One, brillo suave, caras muy expresivas.
- **Siempre en movimiento.** Nada de quedarse en una sola escena: escenas cortas, fondos distintos, cámara viva, personajes que respiran, parpadean y reaccionan.
- **Humor en todo el video**, con frases propias de cada canal. Se burla de lo que la gente hace, nunca de cómo es. Sin groserías. En el canal de niños, humor para niños.
- **Al menos 1 minuto** por video, salvo que el usuario diga otra cosa.
- Variar fondos, música, títulos, chistes y ritmo entre videos. No producir en serie con la misma plantilla.
- **Primero el guion, luego la producción.** No gastar voces hasta que el usuario lo apruebe.
- Nada de contenido sexual ni de imitar la cara o la voz de personas reales.
- Datos: verificarlos y poner la fuente en una tabla al final del guion.
- Público y personajes de cada canal son distintos: no mezclar a Mapo ni sus frases en otros canales.

### Solo Mapo Enseña
No cambiar el diseño ni la voz de Mapo. No parece doctor. Sin ajolotes ni temas del espacio exterior. Habla según `guiones/estilo-mapo.md`. Los largos duran más de 9 minutos y cierran con una pantalla final que anuncia el siguiente. **Beto ya sale demasiado:** no ponerlo por costumbre; usar otros personajes, según el tema. Los cortos también llevan humor adulto (insinuado, sin groserías). Cortos ya hechos: picante, bostezo, dedos arrugados, hipo, cebolla y cosquillas. Cortos que siguen, uno a uno: cruda (guion en `guiones/corto-07-cruda.md`, por aprobar), gases, ronquidos, pena que te pone rojo, mariposas en el estómago y sueño después de comer. El siguiente largo es el del refresco. Pendiente: aprobar `guiones/largo-03-refresco.md` (no producirlo antes).

### Solo Grúa 9
Serie original de comedia para adultos, horizontal, con capítulos de unos 20 minutos y una historia que avanza por temporada. Biblia en `guiones/grua9/biblia.md`. Sin narrador en los capítulos; los cortos con narrador son solo de prueba y no se publican. Casi nada de texto en pantalla y subtítulos aparte: saldrá en español y luego en inglés. Personajes en `grua9/extra.js`; para verlos: `node grua9/hoja/hoja.js <carpeta>`. Guion del corto (`guiones/grua9/corto-00.md`) aprobado. Dibujos aprobados. Voces del corto ya generadas en `corto00/raw/` (no repetirlas); para oírlas juntas: `python3 oir.py salida.mp3` desde `corto00/`. Pendiente: que el usuario apruebe las voces antes de animar.

## Trabajo con GitHub
Repositorio **público**. Commit y push directo a `main`, sin pull request. Nunca subir claves, `.env`, enlaces firmados, videos, cuadros ni paquetes instalados. Si hay duda de si algo es secreto, preguntar antes. Los videos terminados se mandan al usuario: no se guardan aquí.

## Preparar la máquina
```sh
npm ci
pip install -r requirements.txt     # y ffmpeg
```
Si Chromium ya viene instalado, no descargarlo otra vez.

## Mapa
| Dónde | Qué |
|---|---|
| `engine.js`, `hosts.js`, `film.js` | Motor, Mapo, y piezas de dibujo (`shape`, `stick`, `eye`, `mouth`, `kf`, `seq`, `back`, `io`) |
| `largo01/base.js` | Cámara, subtítulos, letreros, personajes y efectos |
| `largo01/fondos.js` | Escenarios y utilería |
| `largo01/sonido.py` | Instrumentos, estilos de música (`E`) y efectos, todo hecho con código |
| `largo02/` | **El ejemplo más completo y corregido.** Copiar su estructura |
| `ep2`–`ep6`, `gag/` | Videos verticales de Mapo (sistema anterior) |
| `guiones/` | Guiones, estilo de Mapo y plan de películas |
| `youtube/`, `largo01/miniatura/`, `canal/` | Subtítulos, textos, miniaturas y portada |

## Hacer un video nuevo
Cada video va en una carpeta **en la raíz** (por ejemplo `peli01/`) con partes `p1`, `p2`… Los scripts usan rutas `../../largo01/`, así que no meterla más adentro.

1. **Voces:** ElevenLabs. Guardar los audios en `raw/` y su texto y tiempos en `raw/voces.json` (ver `largo02/raw`). Mirar los créditos antes. Nunca repetir una generación solo por reintentar: se cobra otra vez. Si se acaban los créditos, avisar al usuario: él recarga.
2. **Orden y pausas:** `guion.py`. Luego `python3 prep.py` corta las voces y crea `times.json`, `words.json` y `dur.json`.
3. **Dibujo:** `pN/parte.js` define `ESC=[[inicio,función,transición],…]` y `LET(x,t)`. Los tiempos salen de las voces: `at('g1_2')`, `w_('g1_2',3)`, `fin('g1_2')`.
4. **Revisar cuadros** (desde `pN`): `A=640 C=3 bash ../../largo01/ver.sh 1 5 9` deja la hoja en `/tmp/v.jpg`.
5. **Sonido:** `python3 mezcla.py && python3 ../../ep6/norm.py` (queda a −14 LUFS).
6. **Pintar:** `bash ../../largo01/render.sh`. Solo un tramo: `bash ../../largo01/parche.sh inicio fin`.
7. **Juntar:** una parte con `bash ../../largo01/parte.sh`; varias con `python3 unir.py` desde la carpeta del video.
8. **Subtítulos:** `python3 ../srt.py salida.srt p1 p2`.

**Vertical (1080×1920):** poner `VERT=1` delante de `ver.sh`, `render.sh` y `parche.sh`. Las escenas pensadas para horizontal salen recortadas en vertical: componer desde el principio para el formato del video.

## Revisión antes de entregar
- `python3 revisa_voz.py` y `node ../revisa_cortes.js`: ninguna palabra cortada ni metida en la escena siguiente. Fue el error más notorio que encontró el usuario.
- Escuchar el audio completo con Whisper y compararlo con el guion.
- Mirar muchos cuadros: cabezas cortadas, bandas negras, subtítulos sobre la boca, letreros que tapan, cuadros congelados.
- Colores siempre con 6 dígitos hex en `title`, `eye` y `luz`.

## Reglas de YouTube (consultadas el 31 de diciembre de 2026)
- Vertical o cuadrado de hasta 3 minutos cuenta como Short. Si pasa de 1 minuto y recibe **cualquier reclamo de Content ID, se bloquea en todo el mundo**: música y audio siempre propios. <https://support.google.com/youtube/answer/15424877>
- El Programa de Socios pide, a canales nuevos desde el 1 de febrero de 2027, 1,000 suscriptores más 8,000 horas en 365 días o 20 millones de vistas de Shorts en 90 días. <https://support.google.com/youtube/answer/12843009>
- "Creado para niños": sin comentarios ni anuncios personalizados. <https://support.google.com/youtube/answer/9527654>
- Contenido reutilizado o repetitivo puede quitar la monetización de todo el canal. <https://support.google.com/youtube/answer/1311392>

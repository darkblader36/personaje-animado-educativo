# personaje-animado-educativo

Proyecto editable de **Mapo Enseña**: videos verticales animados donde Mapo, un mapache con sudadera naranja, explica curiosidades. Todo se dibuja con código (Canvas 2D) y se renderiza cuadro por cuadro.

| Carpeta | Contenido |
| --- | --- |
| raíz (`film.js`, `mix.py`, `au/`) | Episodio 1: ¿Por qué se te escurre la nariz cuando comes picante? |
| `ep2/` | ¿Por qué bostezas cuando ves a alguien bostezar? |
| `ep3/` | ¿Por qué se te arrugan los dedos en el agua? |
| `ep4/` | ¿Por qué te da hipo? |
| `ep5/` | ¿Por qué lloras al cortar cebolla? |
| `ep6/` | ¿Por qué no puedes hacerte cosquillas tú mismo? |
| `canal/` | Foto de perfil, portada y descripción de YouTube |
| `totopo/` | Prueba de estilo inicial |

`engine.js` es el motor, `hosts.js` dibuja a Mapo y `render.js` genera los cuadros. En cada episodio: `words.json` y `times.json` son el guion y los tiempos, `au/` las voces y `raw/` las tomas originales.

## Requisitos

Node, ffmpeg y Python con `numpy`, `scipy`, `librosa` y `soundfile` (`faster-whisper` solo para `tr.py`).

```sh
npm install
npx playwright install chromium
```

## Generar un episodio (ejemplo: ep6)

```sh
cd ep6
cat lib.js own1.js own2.js > ep.js          # dibujo
cat mixlib.py mixown.py > mix.py            # música y efectos
python3 mix.py && python3 norm.py           # crea mix.wav
for k in 0 1 2; do node ../render.js film fr $k 3 3045 & done; wait
bash enc.sh                                 # crea mapo_cosquillas.mp4
```

El último número es el total de cuadros (duración × 30). Los videos, cuadros y WAV no se guardan en el repositorio: se vuelven a generar con estos pasos.

---
name: openverse
description: Busca y baja imágenes y audios con licencia abierta (CC0, dominio público y Creative Commons) desde Openverse, sin clave, y deja el crédito anotado. Úsala en la fase de diseño o de sonido de un video cuando haga falta una textura, una foto de archivo, un efecto de sonido o un ambiente real que no convenga generar con IA, o cuando la persona usuaria nombre Openverse.
---

# Openverse: imágenes y audios de licencia abierta

Openverse (openverse.org) reúne más de 800 millones de imágenes y audios con licencia abierta de Flickr, Wikimedia, museos, Freesound, Jamendo y otras fuentes. Sirve para traer material **real** (texturas, fotos de archivo, grabaciones, ambientes, efectos) y así evitar el aspecto de IA.

## Cuándo usarla

- Texturas y materiales reales para fondos por capas (papel, cartón, tela, concreto, grano de película).
- Fotos de archivo o de dominio público (museos, Wikimedia) cuando la estética lo pide (collage, editorial, retro).
- Audios: ambientes (ciudad, lluvia, oficina), foley y efectos reales que no están en woven-sfx ni salen bien con earshot.
- No la uses para personajes (esos vienen de sus fichas) ni para copiar una referencia de estética.

## Cómo

Corre el script `scripts/openverse.py` de la carpeta de esta skill (su ruta sale como "Base directory" al cargarla), desde la carpeta del proyecto del video. No hace falta clave ni instalar nada; en Windows usa `python` o `py`:

```
python "<carpeta de la skill>/scripts/openverse.py" buscar audio "city ambience" --n 8
python "<carpeta de la skill>/scripts/openverse.py" buscar imagen "kraft paper texture" --formato vertical
python "<carpeta de la skill>/scripts/openverse.py" bajar audio <ID> --a audio/openverse
python "<carpeta de la skill>/scripts/openverse.py" bajar imagen <ID> --a img/openverse
```

- Busca en inglés y con palabras concretas ("paper texture", "rain on window", "camera shutter"), no con ideas abstractas.
- Licencia por defecto `libre` (CC0 y dominio público: no exige crédito). Con `--licencia comercial` salen también CC BY y CC BY-SA, que **sí exigen crédito**: avísale a la persona usuaria y pon el crédito en la descripción del post o en el cierre.
- Nunca uses resultados con licencia NC (no comercial) ni ND (sin modificaciones) en un video para una marca o cliente.
- `bajar` deja el archivo y agrega una línea a `creditos.md` en la misma carpeta. Al entregar el video, muestra ese archivo.
- Revisa la imagen antes de usarla (ábrela y mírala): que no tenga marcas de agua, logos ni personas reconocibles sin permiso.
- Si el script no puede conectar (red bloqueada o límite de pedidos 429), espera un minuto o busca a mano en openverse.org y pide que baje el archivo a la carpeta del proyecto.

## Cómo encaja en el video

- Imágenes: trátalas como capa (fondo, textura encima con mezcla multiply/overlay, recorte). Cada una con una función en la coreografía, igual que los elementos generados.
- Audios: recórtalos y mézclalos con `media-use`; un ambiente bajo toda la pieza y los efectos puntuales pegados a movimientos.

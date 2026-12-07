# Receta 2: motion graphics tipo libro pop-up con Google Flow

Fuente de la técnica: reel de @geroparrado ("Así se hacen estos motion graphics virales con Claude, en 3 pasos"). Se toma la técnica, no su contenido ni su marca.

**Qué es:** una escena armada por capas (fondo, piso y objetos) generadas por separado, que se levanta como un libro pop-up mientras el texto grande vive dentro de la escena, con un movimiento algo entrecortado de película vieja.

**Cuándo usarla:** explicar un lugar, un producto, un proceso o una idea con objetos (edificio, tienda, oficina, máquina). Ofrécela cuando el guion tiene algo "que mostrar" y hay acceso a Google Flow (plugin gflow) o a otra herramienta de imagen.

## Los 3 pasos

1. **Las imágenes, cada cosa por separado**
   - Genera en Google Flow (gflow; o con Claude in Chrome dentro de Flow; o con la gema de Nano Banana Pro) tres tipos de imagen, **cada una sola**: el fondo, el piso y cada objeto que se quiere mostrar.
   - Mismo estilo, luz y ángulo de cámara en todas (dilo igual en cada prompt). Objetos sobre fondo liso o transparente; el fondo sin objetos; el piso solo.
   - Así cada capa se mueve por su lado en hyperframes. Guarda en `img/fondo`, `img/piso` y `img/objetos`.
   - Las imágenes no gastan créditos de Flow; si se pide además un clip de video, pide aprobación antes.
2. **El texto dentro de la escena**
   - Letra muy gruesa (por ejemplo Rubik Black), en un tono oscuro del color de acento (en la receta original, verde oscuro).
   - Sombra suave y colocado **detrás** del objeto que se muestra (en z entre el piso y el objeto), como si viviera en la escena.
3. **El movimiento**
   - Todo salta como un libro pop-up: cada capa se levanta desde plana (`rotationX` de 90 a 0 con el origen en la base, o `scaleY` desde 0) con un rebote corto, en orden: piso, fondo, objetos, texto.
   - Cada palabra aparece cuando se dice (sincronía con la voz).

**El truco:** que vaya un poco entrecortado, como película vieja (stop-motion): anima en "doses" o "treses" (12 u 8 cuadros por segundo; en GSAP `ease: "steps(n)"` o redondeando el tiempo a pasos de 1/12 s) mientras el render sigue a 30 fps. Opcional: un leve temblor de posición entre cuadros y grano de película encima (textura real de Openverse). Eso lo hace verse de cine y no de computadora.

## Cómo encaja con las 5 instrucciones

- Encadenado: el piso al levantarse empuja el fondo, y el fondo deja caer el objeto.
- Cámara que sigue: la cámara avanza hacia el objeto que se nombra.
- Objeto que se transforma: el objeto de una escena se dobla como página y se convierte en el piso de la siguiente.

## Sonido

Un "fwip" de papel o cartón al levantarse cada capa y un golpe suave al asentarse: real-sfx o earshot (`paper`, `cardboard`, `pop-up`), o Openverse.

## Revisión

- ¿Las capas comparten luz y ángulo?
- ¿El texto está detrás del objeto y se lee?
- ¿El entrecortado se nota a propósito (pasos parejos) y no como un error de render?

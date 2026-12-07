# Receta 1: subtítulos virales con rebote

Fuente de la técnica: reel de @geroparrado ("Así se hacen estos subtítulos virales, con Claude en 3 pasos"). Se toma la técnica, no su contenido ni su marca.

**Qué es:** subtítulos grandes y animados palabra por palabra, donde la palabra importante de cada frase domina la pantalla. Funciona sobre video de persona hablando, sobre una escena animada o sobre un clip de Flow.

**Cuándo usarla:** reels de redes con voz o narración (talking head, tutorial, opinión, producto). Es la opción por defecto para los subtítulos de reels de redes, salvo que la estética elegida pida otra cosa; en producción profesional, ofrécela como una opción más.

## Los 3 pasos

1. **La letra (dos tamaños, dos familias)**
   - Palabra clave: muy grande, letra gruesa sin remates (sans geométrica pesada; por ejemplo Clash Display, o la de marca si es gruesa).
   - Resto de la frase: chico, en una letra fina con remates (serif liviana), pegado justo arriba o abajo de la palabra grande.
   - Una palabra clave por frase en pantalla (máximo dos), elegida por significado, no por largo.
2. **El color**
   - La palabra grande lleva un degradado de **un solo color** (amarillo, verde o el acento de la marca): más saturado en los extremos y casi blanco en el centro.
   - Sombra oscura suave alrededor (no contorno duro), para que se lea sobre cualquier fondo.
   - El texto chico va en blanco o en el neutro del video.
   - Esta palabra en degradado cuenta como el resaltado de la pantalla (regla de 1 o 2 resaltados y un solo acento): no le agregues además el fondo de color.
3. **El movimiento**
   - Cada palabra entra con rebote: cae desde arriba, se pasa un poco y vuelve a su lugar (como una pelota). En GSAP: `y` desde -60 a 0 con `back.out(2)` o `elastic.out(1, 0.5)` de 0.35 a 0.5 s; el texto chico con `back.out(1.4)` y más corto.
   - La palabra grande rebota un poco más fuerte que las chicas; no todas igual.

**El dato clave:** cada palabra entra exactamente cuando se dice, ni antes ni después. Saca los tiempos por palabra de la voz (transcripción con tiempos de la voz provisional o final; `/watch` o la transcripción de hyperframes) y ancla cada entrada a ese tiempo. Si cambia la voz, se vuelven a sacar los tiempos.

## Cómo encaja con las 5 instrucciones

- Máscara de texto: el texto chico puede salir desde una máscara mientras la palabra grande rebota.
- Encadenado: la palabra grande, al caer, empuja el texto chico a su lugar.
- Sincronía con la voz: es el corazón de esta receta.

## Sonido

Un golpe suave o "pop" corto en las palabras clave grandes (no en todas): woven-sfx, earshot o real-sfx.

## Revisión

- ¿Se lee la palabra grande sobre el fondo más claro y el más oscuro del video?
- ¿Ninguna palabra entra antes de decirse?
- ¿Un solo color de acento en todo el video?

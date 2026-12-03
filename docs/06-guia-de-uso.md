# Guía de uso de Calibre3D

---

Esta guía es para el día a día: medir piezas con la cámara, entender lo que sale y encontrar luego
las medidas. Si el ordenador aún no tiene Script Launcher ni el entorno listo, empieza por la
[Primera instalación](05-primera-instalacion.md).

## La ventana de un vistazo

Al abrir Script Launcher, elige **Calibre3D** en el desplegable de arriba a la izquierda (se
recuerda para la próxima vez). La ventana tiene dos partes:

- **A la izquierda, las tarjetas**, de arriba abajo en el orden en que se usan: **Python**,
  **Proyecto**, **Entorno**, **Cámara**, **Medir** y **Biblioteca**.
- **A la derecha, Actividad**: lo que está haciendo el programa en cada momento, el resultado de la
  última medida y sus imágenes. Ahí también se abren la cámara en directo y la biblioteca.

Si las tarjetas de arriba dicen 🟢 **Python 3.12 listo**, una carpeta de proyecto y 🟢 **Listo**,
todo está preparado. Si alguna está en rojo o naranja, sigue lo que dice debajo o mira la
[Primera instalación](05-primera-instalacion.md#si-algo-falla).

Siempre que no sepas qué hacer, pulsa el botón azul: es el siguiente paso.

## Una sesión de medida

### Antes de empezar

- **Calienta la cámara unos 10 minutos**: conéctala al llegar y haz otras cosas mientras tanto. La
  medida cambia un poco con la temperatura.
- Comprueba que **el tapete y la cámara no se han movido**. Si se han movido, tendrás que repetir el
  plano y el centrado, y quizá los patrones.
- Si quieres ver la cámara, pulsa **Ver cámara** en la tarjeta **Cámara**, y **Parar cámara** al
  acabar. No hace falta cerrarla antes de medir: los pasos la cierran solos, porque calibre3d
  necesita la cámara para él solo.

### 1. Plano: una vez por sesión

Deja **el tapete vacío** y pulsa **1. Plano**. calibre3d aprende dónde está la mesa para medir la
altura de las piezas desde ahí. Al terminar, junto al botón pone cuándo se hizo y cuánto ruido
tiene, por ejemplo «Hecho el 1 nov, 22:10 · ruido 0,04 mm». Un ruido de unas centésimas es normal.

Repítelo si mueves el tapete o la cámara, o si una medida avisa de que el tapete ha cambiado.

### 2. Centrar: cuando se haya movido algo

Pon una **moneda sobre la cruz** del tapete y pulsa **2. Centrar**. En Actividad dice cuánto mover
el tapete y hacia dónde, con una imagen de lo que ve la cámara. Mueve el tapete y repite hasta que
diga «Centrado». Así las piezas quedan justo debajo de la cámara, donde mide mejor.

### 3. Patrón: la primera vez, y cuando cambies la cámara de sitio

Los patrones corrigen el error que la cámara comete siempre igual, por ejemplo que el largo salga
siempre casi 1 mm corto.

1. Mide con el **calibre de mano** una pieza que tengas a mano: su largo, ancho y espesor, con todos
   los decimales que puedas.
2. Ponla dentro del círculo del tapete y pulsa **3. Patrón**.
3. Escribe un nombre (por ejemplo `patron_grande`) y sus tres medidas reales en mm. Vale coma o
   punto. Pulsa **Medir patrón**.
4. Repítelo con **otra pieza de tamaño distinto**: que se lleven al menos 5 mm. Con dos o más, la
   corrección sale mucho mejor que con una.

Junto al botón pone cuántos patrones hay y qué corrección dan («2 patrones · L,A ×1,0012
+0,95 mm…»). Desde ese momento, todas las medidas salen corregidas solas. Si pone **Sin
calibrar**, las medidas salen tal cual las ve la cámara.

Consejos: usa patrones parecidos a tus piezas (redondeados si tus piezas lo son) y colócalos
centrados, como colocarás las piezas. Para empezar la calibración de cero, borra el archivo
`datos/calibracion.json` de la carpeta del proyecto.

### 4. Medir: cada pieza

1. Pon la pieza **dentro del círculo**, lo más centrada que puedas.
2. Pulsa **4. Medir**.
3. Escribe un nombre para la pieza (letras, números, `-` y `_`, sin espacios; por ejemplo
   `muestra_001`) y pulsa **Guardar**. Un nombre que ya existe no se acepta, para no borrar una
   medida anterior sin querer.
4. En unos segundos aparece el resultado arriba de Actividad y, debajo, sus imágenes.

Retira la pieza, pon la siguiente y vuelve a pulsar **4. Medir**. No hace falta repetir el plano
entre pieza y pieza.

Mientras un paso trabaja, los demás botones esperan. Si algo falla, el error sale en rojo en
Actividad y el último resultado se queda como estaba.

## Leer el resultado

Arriba de Actividad queda una franja con la última medida. Se mantiene hasta la siguiente medida,
aunque hagas otras cosas.

| Dato | Qué es |
|---|---|
| **Largo (L)** | El lado largo del prisma mínimo: la caja más pequeña que contiene la pieza, vista desde arriba. |
| **Ancho (A)** | El lado corto de esa misma caja. |
| **Espesor (E)** | La altura de la pieza sobre el tapete, en su punto más alto (sin contar puntos sueltos de ruido). |
| **Feret máx** | La mayor distancia en línea recta entre dos puntos del contorno, en cualquier dirección, también en diagonal. Siempre es igual o mayor que el largo. En una pieza alargada en diagonal puede ser bastante mayor. |
| **Prisma mínimo** | La caja de largo × ancho × espesor, dibujada a escala con sus lados L, A y E, y su **volumen en cm³**. Es el volumen de la caja, no el de la piedra: una pieza redondeada solo llena parte de ella. |

Todas las medidas son en milímetros. Si ya hiciste los patrones, salen corregidas.

### Las imágenes

Debajo de la salida aparecen, en este orden:

1. **La foto de la pieza**: lo que vio la cámara, en color, en el momento exacto de medir. No hace
   falta hacerla aparte. Se guarda como `datos/resultados/<nombre>_foto.png`. Si la cámara no envió
   color esa vez, pone «Sin foto…» y la medida vale igual.
2. **El mapa de calor**: la pieza vista desde arriba, coloreada por espesor (amarillo, lo más alto;
   azul oscuro, lo más bajo), con líneas blancas de igual altura. El contorno **naranja** es la
   huella de la pieza y el rectángulo **rojo discontinuo** es el prisma mínimo. El mapa está girado
   para que el largo quede en horizontal.
3. **La vista**: la imagen completa de la cámara con lo que calibre3d ha detectado marcado encima.
   Sirve para comprobar que ha medido la pieza y no otra cosa.

### Los avisos

Si calibre3d ve algo raro, lo dice en naranja debajo del resultado. La medida se guarda igual,
pero conviene repetirla.

| Aviso | Qué hacer |
|---|---|
| Pieza lejos del centro | Centra la pieza en el círculo y vuelve a medir con otro nombre. |
| La pieza toca el borde de la imagen | La pieza no cabe entera: céntrala, o es demasiado grande para el montaje. |
| … de la huella sin profundidad | Hay zonas muy brillantes u oscuras que la cámara no ve. Cambia la luz o gira la pieza. |
| La «pieza» ocupa más de la mitad de la imagen | El tapete se ha movido desde el último plano: retira la pieza y repite **1. Plano**. |
| Ruido del plano alto | Revisa la luz y que el tapete esté limpio y plano, y repite **1. Plano**. |

### Probar sin cámara

**Demo sin cámara**, en la tarjeta **Medir**, mide una pieza simulada de unos 60 × 40 × 20 mm. Sirve
para ver cómo funciona todo sin conectar nada. La demo no tiene foto, no aplica los patrones y no
aparece en la biblioteca.

## Guardar una foto suelta

Para hacer una foto sin medir (de una pieza, del montaje…), pulsa **Guardar imagen** en la tarjeta
**Cámara**, escribe un nombre y pulsa **Guardar**. Si la cámara está abierta con **Ver cámara**, se
guarda justo lo que se ve en pantalla. Las fotos van a `datos/fotos/<nombre>.png`.

## La biblioteca

Pulsa **Biblioteca** para ver todas las medidas guardadas, de la más nueva a la más antigua, de 20
en 20. Cada fila tiene el nombre y la fecha, el largo, el ancho, el espesor, el Feret, el volumen
del prisma en cm³ y un ⚠ si la medida tuvo algún aviso (pasa el ratón por encima para leerlo).
**Volver** regresa a Actividad.

### Buscar y filtrar

- **Buscar por nombre**: escribe parte del nombre, da igual en mayúsculas o minúsculas.
- **Largo**, **Ancho** y **Espesor**: escribe un mínimo, un máximo o los dos, en mm. Por ejemplo,
  espesor entre `15` y `20,5`. Un campo vacío no filtra. Si un campo se pone en rojo, no es un
  número y no se tiene en cuenta.
- **Limpiar** borra todos los filtros.

Arriba pone cuántas medidas pasan el filtro, por ejemplo «2 de 37 mediciones».

### Exportar a Excel o LibreOffice

**Exportar CSV** guarda las medidas en un archivo que se abre con Excel o LibreOffice en español.
Puedes exportar las marcadas, la página o todas las que pasan el filtro; el botón de cada fila
exporta solo esa. Te pregunta en qué carpeta y le pone al archivo la fecha y la hora, por ejemplo
`mediciones-2026-11-24_153012.csv`. Nunca sobrescribe otro archivo.

El archivo tiene una columna por dato: nombre, fecha, largo, ancho, espesor, Feret, volumen del
prisma (en mm³) y avisos.

### Borrar

El botón de borrar de una fila borra esa medida. Para borrar varias, márcalas (o pulsa **Toda la
página**) y pulsa **Borrar seleccionadas**. Siempre pregunta antes. **No se puede deshacer**: se
borran la medida, su foto y sus imágenes.

## Dónde se guarda todo

Todo queda dentro de la carpeta del proyecto calibre3d:

| Qué | Dónde |
|---|---|
| Las medidas (una por pieza) | `datos/resultados/<nombre>.json` |
| Foto, mapa de calor y vista de cada pieza | `datos/resultados/<nombre>_foto.png`, `_mapa.png` y `_vista.png` |
| Las fotos sueltas | `datos/fotos/<nombre>.png` |
| El plano | `datos/plano.json` |
| La calibración con patrones | `datos/calibracion.json` |

Para hacer una copia de seguridad, copia la carpeta `datos` entera.

## Consejos para medir mejor

- Calienta la cámara y haz el plano al empezar cada sesión.
- Centra cada pieza en el círculo: lejos del centro, el largo y el ancho de las piezas redondeadas
  pueden errar más de 0,2 mm.
- Evita la luz directa del sol y los reflejos: las zonas muy brillantes se quedan sin medir.
- Pon nombres que se ordenen bien, con ceros delante: `muestra_001`, `muestra_002`…
- Si una medida te parece rara, mira la vista: comprueba que ha detectado la pieza entera.

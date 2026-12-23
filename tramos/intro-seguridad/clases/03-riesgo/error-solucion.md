# Lo que faltó comprobar

**Caso ficticio.** Los errores están en las notas 2 y 3.

## Nota 2: perder una vía no equivale a perder un acceso

Volvé al mapa completo y tapá solo compras. Pedidos conserva caja, que sigue contando con sello y tarjeta. Reparto conserva la tarjeta. El total correcto es cero bajas adicionales.

En la nota 4 sí hay una baja. Sin tarjeta, caja pierde un requisito de su única vía. Compras todavía dispone del sello, así que sirve para recuperar tanto pedidos como reparto.

## Nota 3: la tarjeta no alcanza para caja

Tapá el sello. En la primera vuelta caen compras y caja: para caja necesitás la tarjeta **y** el sello. En la siguiente vuelta cae pedidos porque ya no queda ninguna de sus dos vías. Son tres bajas adicionales. Corregí el parte: sin el sello tampoco se puede recuperar pedidos.

La nota 6 sí se sostiene. En reparto, la tarjeta sola es una vía completa. No hace falta que funcione compras.

## Cómo contrastar las notas de archivos

En la nota 1, buscá la ruta reparada en el registro: no figura. Compará su hash actual con el del cierre, que sigue siendo la referencia para esa lista.

En la nota 5, extraé cada una de las otras dos listas del paquete elegido con `tar -xOzf`, cada una a un nombre nuevo de ensayo. Comprobá que las extracciones terminaron bien. Los hashes de lo extraído coinciden con el cierre y difieren de los del registro posterior. Las listas que conservaste en el almacén sí coinciden con ese registro.

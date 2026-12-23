# Solución: la guía para quien siga

Las equivocadas son la **3**, la **6** y la **8**.

## Las tres equivocadas

**3. Los mismos datos dan la misma clave.** HKDF no usa nada al azar. Derivar de nuevo devuelve la clave que ya se filtró. **Evidencia:** en el verificador, «mismo secreto y mismo uso, misma clave» da `bien` con la copia corregida. **Prueba mínima:** llamar dos veces a `derivar(secreto, "caldera")` y comparar: son iguales. **Qué hacía falta:** preguntarse qué dato cambió. Para tener otra clave alcanza con cambiar el info, por ejemplo de `v1` a `v2`. Después hay que volver a cifrar la planilla. Las copias que alguien se haya llevado siguen abriendo con la vieja.

**6. HKDF no agrega valores posibles.** La clave mide 32 bytes, pero hay tantas como frases probables. **Evidencia:** el §4 del RFC 5869 dice que HKDF no puede aumentar la entropía. **Prueba mínima:** `pin.py` da una clave de 32 bytes y la encuentra en menos de un segundo, porque prueba PIN y no claves. Con una frase los valores son más, y la cuenta es la misma: se prueban frases. **Qué hacía falta:** mirar lo que entra, no el largo de lo que sale.

**8. Que abra no muestra separación.** Dos planillas con la misma clave también abren, cada una con «su» clave. **Evidencia y prueba mínima:** `tren.py`, tal como viene, abre las dos planillas sin errores, y con `filtrar caldera` se ve que una sola clave abre todo. **Qué hacía falta:** buscar una prueba que dé distinto si las claves no están separadas. Es la contraria: abrir pasajeros con la clave de la caldera tiene que dar rechazo.

## Las correctas que se les parecen

- **1** es correcta: es lo que muestra `filtrar caldera` con la copia corregida. Se sostiene porque el secreto es fuerte.
- **2** es correcta: el salt no es secreto y se puede volver a usar. Lo que separa las planillas es el info.
- **4** es correcta: con el mismo secreto y otro info sale otra clave. Se parece a la 3. La diferencia es que acá un dato cambia.
- **5** es correcta: con el secreto se calcula cualquier info, también uno que todavía no existe.
- **7** es correcta y se parece a la 8: por eso mismo que abran no alcanza como prueba.
- **9** es correcta: que la cuenta dé siempre lo mismo es lo que permite no guardar las claves. Es la misma propiedad que hace falsa a la 3.

Los atajos no sirven acá: la afirmación más larga es correcta, y la 1 con la 5, o la 2 con la 4, son parejas sin ningún error.

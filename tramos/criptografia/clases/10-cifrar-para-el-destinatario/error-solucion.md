# Solución: la guía para la segunda notebook

Las equivocadas son la **3**, la **6** y la **8**.

## Las tres equivocadas

**3. Que abra no dice quién la hizo.** La copia se hace con la clave pública, que puede tener cualquiera. **Evidencia y prueba mínima:** `python tercero.py inventar` y después `python abrir.py`. El `visitas.txt` inventado abre, y `tercero.py` no lee ninguna clave privada. **Qué hacía falta:** preguntar quién puede tener la clave con la que se hace la copia. Con una sola clave compartida, la frase se acercaría a la verdad: habría que sumar al taller y a quien la haya copiado.

**6. Una copia vieja del mismo archivo abre.** El info de visitas es igual hoy que hace un mes, y la copia vieja es auténtica. **Evidencia y prueba mínima:** `python respaldar.py`, `python tercero.py llevarse`, cambiar el original, `python respaldar.py`, `python tercero.py reponer` y `python abrir.py`. Abre y muestra el texto anterior. **Qué hacía falta:** mirar qué dice el info y qué no. Dice el nombre; no dice de cuándo es.

**8. Las claves nuevas no protegen lo anterior.** Las copias que ya existen se hicieron para la clave vieja, y quien la copió las sigue abriendo. **Evidencia y prueba mínima:** con la clave vieja guardada en `caja`, `python preparar.py --claves-nuevas` y `python abrir.py --con caja`. Las tres abren. **Qué hacía falta:** separar las copias que vienen de las que ya están. Hay que crear claves nuevas, sí, y además dar por leído lo anterior.

## Las correctas que se les parecen

- **1** es correcta: `python abrir.py --con notebook` no abre ninguna. Vale para todas las copias hechas con esa clave, sin importar qué notebook las hizo.
- **2** es correcta: la copia mide siempre 1136 bytes más que el original. Es lo que calculaste en la parte 1.
- **4** es correcta: cada copia usa un secreto nuevo. Lo muestra `python primera_copia.py`. Para saber si cambió, se comparan los originales o sus huellas.
- **5** es correcta y se parece a la 6: ahí el info sí cambia, porque es otro archivo. Lo muestra `python tercero.py intercambiar`.
- **7** es correcta: hacen falta las dos partes. Con una mitad ajena en su lugar, `python abrir.py` da `InvalidTag` en las tres.
- **9** es correcta: el aviso es el mismo con otra clave, con otro info y con las copias intercambiadas.

Los atajos no sirven acá: entre las equivocadas está la más corta, no está la más larga, y dos de ellas no tienen al lado una frase parecida.

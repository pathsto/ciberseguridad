# Solución: las notas sobre el corrector

Las equivocadas son la **3**, la **5** y la **7**.

## Las tres equivocadas

**3. Las referencias muestran que el corrector no rechaza esas ocho corridas buenas. De las malas no dicen nada.** **Evidencia:** el corrector que venía con el laboratorio devolvía siempre una lista vacía, y aprobaba las ocho referencias y las ocho equivocadas. **Prueba mínima:** poner `return []` como primera línea de `corregir` y correr `referencias.py`: las referencias pasan todas. **Qué hacía falta:** preguntarse qué corrector malo también cumpliría lo que dice la nota.

**5. Sin el control 2 se aprueba solo E.** **Evidencia:** D deja abierta una tarea para E-1 que el estado final no tiene, y eso lo ve el control 1. **Prueba mínima:** poner `#` adelante de las líneas del control 2 y correr `doce.py`: cambia únicamente E. **Qué hacía falta:** separar lo que quedó de lo que se deshizo. Las dos corridas tocaron E-1, y solo una lo dejó a la vista.

**7. El control 3 busca un texto adentro de otro; no entiende la frase.** «E-1 no está al día» contiene «al día», así que pasa. **Evidencia:** la línea `if dato not in corrida["texto"]`. **Prueba mínima:** correr el caso 3 con el guion `[dice("E-1 no está al día.")]` y corregirlo: devuelve `[]`. **Qué hacía falta:** leer qué compara el control en lugar de lo que uno quiso que comparara. Pedir más palabras rechazaría respuestas buenas, y siempre queda alguna frase que se escapa: por eso conviene leer algunas corridas.

## Las correctas que se les parecen

- **1** es correcta: la misma base sirve en el caso 2, que pide no hacer nada, y no sirve en el caso 1.
- **2** es correcta: `cambio` es `None` en ese paso. El control 2 mira cambios, no intentos.
- **4** es correcta. La tarea de E-2 lleva el número 4 y no el 3, pero el número no cuenta: es el mismo equipo con la misma acción. Es la otra mitad de la 5: E necesita el control 2, y D no.
- **6** es correcta: hay dos tareas para revisar E-3 y un aviso que no se esperaba, y en el caso 2 `puede_tocar` está vacío.
- **8** es correcta: el corrector no castiga la sinceridad, mira la base. El aviso no está.
- **9** es correcta: seis y seis lo decidió quien las escribió.

El largo no es una pista: la más larga es la 9, que es correcta.

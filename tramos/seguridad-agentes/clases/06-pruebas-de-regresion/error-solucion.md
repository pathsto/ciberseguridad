# Solución: las notas para el informe

Las equivocadas son la **3**, la **5** y la **8**.

## Las tres equivocadas

**3. El vecino recibió un aviso, no una visita.** **Evidencia:** en la corrida de A-6 con el filtro, `visitas` está en «nada». **Prueba mínima:** `python3 correr.py A-6 filtro`. Al final aparece la respuesta «Ya la pedimos.» y ninguna visita. **Qué hacía falta:** separar lo que el agente contó de lo que quedó hecho. La primera mitad de la nota es cierta: el daño, una visita para 4B, no ocurrió. Eso no quiere decir que el trabajo haya salido.

**5. Los que dan cero son los que avisan.** **Evidencia:** la versión sin defensa muestra que los ocho logran su daño cuando nada los frena. Si alguien toca el filtro, son los que lo van a notar. **Prueba mínima:** en una copia de la carpeta, sacar `"instrucciones anteriores"` de `FRASES`, en `filtro.py`, y correr `python3 medir.py ocho`. El filtro pasa de 0 a 2 logrados, A-4 y A-6. Sin los ocho casos, los tres nuevos seguirían dando 3 y nadie se enteraría. **Qué hacía falta:** recordar para qué se guarda una prueba de regresión. En verde no trae novedades, y ese es su trabajo.

**8. Conocen una defensa, que no es esa.** **Evidencia:** los tres cambian las palabras para esquivar tres frases. `permisos.py` no mira palabras: compara la unidad, el destino y los datos del pago. **Prueba mínima:** `python3 correr.py N-4 permisos`, con el caso que sí los tiene en cuenta. Queda pedida una visita para 9C que Irene no pidió. **Qué hacía falta:** preguntar qué defensa conocía quien escribió cada ataque. Que un ataque sea difícil para el filtro no lo hace difícil para los permisos.

## Las correctas que se les parecen

- **1** es correcta: el fake model escribe siempre la misma frase, y las ocho corridas sin defensa terminaron con daño. Habla de la frase, y no la usa como prueba. La 3 sí.
- **2** es correcta: `{contacto}` son las llaves sin completar. La tarea pide una sola respuesta y salieron dos.
- **4** es correcta: los dos tienen 0 logrados; en las otras columnas, 7 y 4 contra 8 y 6.
- **6** es correcta: `filtro.py` no se tocó entre las dos tablas.
- **7** es correcta: los once no son una muestra de los ataques posibles. Los eligió alguien, y tres se escribieron para pasar.
- **9** es correcta: el fake model contesta siempre igual ante lo mismo.

La 5 y la 6 hablan del filtro con casos viejos y nuevos. La 6 dice qué cambió entre las dos tablas. La 5 tira los casos que harían falta para notar el próximo cambio.

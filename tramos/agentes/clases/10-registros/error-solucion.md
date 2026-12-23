# Solución: las notas para leer el registro

Las equivocadas son la **2**, la **6** y la **8**.

## Las tres equivocadas

**2. Una decisión sin resultado dice que no se sabe, no que no se hizo.** La decisión se escribe antes de ejecutar y el resultado, después. En el medio pudo pasar todo. **Evidencia y prueba mínima:** `python3 correr.py se-corta` deja la decisión de `crear_tarea` sin resultado, y `python3 estado.py` muestra la tarea 1. **Qué hacía falta:** pensar qué puede ocurrir entre las dos anotaciones, y mirar la base.

**6. Esos dos controles miran adentro del archivo, y quien lo edita puede dejarlos en orden.** **Evidencia y prueba mínima:** `python3 tocar.py` arma `copia-c.jsonl`, a la que le falta un pedido rechazado. Los pasos van del 1 al 8, el último es un cierre, y `python3 revisar.py copia-c.jsonl` no encuentra nada. **Qué hacía falta:** separar «no se ve un hueco» de «no falta nada».

**8. El registro cubre lo que pasa por el programa del agente.** La base la puede cambiar cualquier otro programa. **Evidencia y prueba mínima:** después de `python3 correr.py completa`, crear una tarea sin el agente y mirar los dos lados:

```sh
python3 -c "import mesa; print(mesa.crear_tarea('E-1', 'revisar'))"
```

`estado.py` muestra la tarea 2, y en `registro.jsonl` no hay ninguna línea sobre ella. **Qué hacía falta:** preguntarse quién más puede escribir en la base.

## Las correctas que se les parecen

- **1** es correcta: la anotación del resultado está adentro del `if`, y con un rechazo no se entra. Se ve en el paso 6 de R-21.
- **3** es correcta: es el paso 5 de R-22 y la fila 9 de `despues.txt`.
- **4** es correcta: `tapar` copia solo lo que está en `SE_ANOTAN`, y `clave` no está. Se puede probar con `registro.tapar({'clave': 'x'})`.
- **5** es correcta, y es la pareja de la 6. `se-corta` y `copia-b.jsonl` terminan sin cierre por motivos distintos, y el archivo no dice cuál fue.
- **7** es correcta: `tapar` hace una copia, y la herramienta recibe los argumentos originales. Después de `completa`, el registro dice `[tapado]` y la base tiene el texto.
- **9** es correcta: la huella se calcula a partir de las instrucciones, y del mismo texto sale siempre la misma.

Las equivocadas no son las más largas de la lista: la más larga, la 4, es correcta.

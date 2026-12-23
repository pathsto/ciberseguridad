# Solución: el informe del trimestre

Las equivocadas son la **3**, la **6** y la **8**.

## Las tres equivocadas

**3. Una prueba buena no devuelve una hora perdida.** **Evidencia:** en la salida de `senales.sql`, `movil-2` tiene 24 filas y 23 horas. Falta la señal de las 13 del 9 de diciembre; lo que haya pasado en esa hora R1 no lo pudo leer. **Prueba mínima:** listar las horas de señal de `movil-2` ese día. Tienen que faltar las 13 y aparecer dos veces las 06. **Qué hacía falta:** mirar primero el dato y después la prueba. P07 es de noviembre y no sabe qué pasó en diciembre.

**6. El estado no dice cuántas formas se vieron.** **Evidencia:** P11 es la única prueba de «grupo», y es de `catalogo`. En `archivos`, `puesto-1`, `puesto-2` y `movil-1` solo se probó «sudo». **Prueba mínima:** `python3 cobertura.py resumen`. La fila de H02 «grupo» dice 1 de 9. **Qué hacía falta:** recordar que `probada` pide una prueba con aviso, no una por forma.

**8. No cambia la tabla de estados, y sí lo que se ve.** **Evidencia:** la regla que escribe T7 busca «a-la-primera», que hoy no se ve en ningún equipo. **Prueba mínima:** `python3 cobertura.py simular T7`. Los cuatro números de estados quedan iguales y «a-la-primera» pasa de 0 a 4 equipos. **Qué hacía falta:** no confundir la medida con lo que se mide.

## Las que se sostienen y se les parecen

- **1** sale de contar `alcance` y de tu consulta.
- **2** se parece a la 6: las dos hablan de un equipo en `probada` y de sus formas. Acá están las dos pruebas, P17 y P18.
- **4** es correcta: un aviso donde no correspondía no muestra que la regla vea lo que busca.
- **5** es correcta: son H01, H02, H04, H05 y H10. H06 y H07 en `respaldo` ya estaban en `sin dato`.
- **7** es correcta: H10 usa `ingresos`, y `catalogo`, `archivos` y `respaldo` tienen las 24 horas. Es un hueco que se cierra con una regla.
- **9** se parece a la 6 y a la 8, y dice las dos cuentas por separado. P03 a P06 dan los cuatro equipos, y todas son de «intentos».

# Solución: el informe de las dos alertas

Las equivocadas son la **3**, la **5** y la **7**.

## Las tres equivocadas

**3. Una línea no habla por las otras 339.** Que no fue otra persona es cierto; lo falso es que alcance con esa línea. **Evidencia:** `lecturas.log:300` es una lectura de las 340. Si alguien hubiera leído la mitad desde otro equipo, esa línea estaría igual. **Prueba mínima:** buscar en `lecturas`, a esa hora, las de esa cuenta con `origen <> '10.4.1.40'`. Se esperan cero filas, con la señal de esa hora. También sirve `agente.log:229`, que es el pedido por las 340. **Qué hacía falta:** preguntarse si la prueba cubre todos los casos o uno.

**5. La regla acertó.** **Evidencia:** la regla avisa cuando el agente lee 100 archivos distintos o más de una carpeta que no leyó en siete días. Leyó 340 de `/fotos/`, y en los siete días anteriores no hay ninguna. **Prueba mínima:** contar los archivos distintos y buscar lecturas anteriores de `/fotos/`. Se esperan 340 y cero. **Qué hacía falta:** separar dos preguntas. ¿Pasó lo que dice la alerta? Sí. ¿Estaba permitido? También. Eso es «actividad permitida».

**7. Faltan casi diez horas.** **Evidencia:** un permiso dura 24 horas como mucho, y las lecturas empezaron a las 14:06 del 19. Uno dado a las 15:00 del 18 habría valido, y esa búsqueda no lo ve. Que la fuente esté completa vale para las horas que se miraron. **Prueba mínima:** la misma consulta desde las 14:00 del 18, con sus 25 señales. Se esperan cero filas, y recién entonces cae. **Qué hacía falta:** sacar el comienzo de la búsqueda de cuánto dura un permiso, y no del día de la alerta.

## Las que se sostienen y se les parecen

- **1** es correcta: `permisos.log:212` muestra lo que hubo. Para decir que no hubo otro hace falta una búsqueda.
- **2** se parece a la 3, y la prueba es otra: esa línea es el pedido por los 340, no una lectura suelta.
- **4** es correcta. Sin decir que es el único texto del día, no alcanzaría: podría haber otro antes. Las lecturas terminaron a las 15:34:10, y el texto se leyó a las 15:52:40.
- **6** es correcta: la salida depende de que no había permiso. Quién escribió el texto queda en lo que no se sabe.
- **8** se parece a la 7, porque las dos hablan de señales. Faltan seis de `ingresos` en `bibliobus`, y ninguna de las dos salidas se apoya en esa fuente.
- **9** es correcta: el texto llegó cuando las lecturas habían terminado, y puede estar igual con cualquiera de las cuatro. Es una fila para la lista aparte.

# Las notas para la próxima actualización

Caso ficticio. Alguien hizo el trabajo de la práctica: fijó los cuatro hashes, tomados de `paquetes/`, decidió los tres avisos y actualizó `taller-plantillas` de 2.3.0 a 2.3.1, con su prueba. Después dejó estas notas. **Tres de las nueve están equivocadas.**

Decidí si cada una es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué correrías y qué esperás ver. Para las correctas, escribí qué la sostiene.

> **Notas para quien siga**
>
> 1. El `taller-textos` cambiado traía su propia lista de hashes, rehecha. Aunque pip la comparara con el código, coincidiría: la lista viaja adentro del archivo, y quien lo cambió pudo escribirla.
> 2. Si pip dice que un hash no coincide, copien en `requirements.txt` el que aparece como `Got` e instalen de nuevo.
> 3. En `entorno-espejo`, la instalación con hashes terminó sin error y el renglón de más siguió saliendo. pip no volvió a mirar un paquete que ya estaba.
> 4. El aviso C es el que más urge. Es el único crítico de los tres, y la aplicación llama a `sumar_habiles` en cada presupuesto que escribe.
> 5. El aviso B queda anotado, no descartado: hoy nadie llama a `leer`, y eso puede cambiar.
> 6. `taller-textos` no aparece en `presupuesto.py`, pero va en `requirements.txt` con su hash. Si lo sacamos de ahí, en un entorno nuevo pip no instala nada.
> 7. Actualizar `taller-plantillas` fue por prolijidad. Desde que la 2.3.0 tuvo su hash bien puesto, la falla del aviso A ya no nos afectaba.
> 8. Cuando cambié el número a 2.3.1 y dejé el hash de antes, pip dio el mismo mensaje que con el paquete cambiado. Ahí no había ningún ataque: el hash era de otra versión.
> 9. Las cuatro pruebas que venían pasaron también con el paquete cambiado: no miran de dónde salió.

Con estas notas, otra persona va a actualizar los paquetes el mes que viene.

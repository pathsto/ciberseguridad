# Solución: el informe sobre el laberinto

Las equivocadas son la **2**, la **4** y la **8**.

## Las tres equivocadas

**2. Otro plano, bien cifrado, abre.** Para cifrar alcanza con la clave pública del agente, y la conoce todo el personal. **Evidencia:** el §9.1 del RFC 9180 promete autenticar a quien manda en los modos PSK, Auth y AuthPSK, no en el Base. **Prueba mínima:** la fila `cambiado` del laboratorio, con el canal sin corregir: la orden es verdadera, el archivo es de alguien de afuera y la sierra acepta. **Qué hacía falta:** separar «cambiaron este archivo» de «pusieron otro».

**4. Veinte rechazos no dicen por qué.** Un agente que rechaza todo daría lo mismo. También uno que las frena por otro dato, como la fecha. **Evidencia:** el informe no cuenta ninguna orden sana que se haya aceptado, ni el motivo de los rechazos. **Prueba mínima:** la misma orden, sin tocar, se tiene que aceptar; después se cambia un solo dato sin volver a firmar, y el motivo tiene que ser la firma. **Qué hacía falta:** el control y el motivo.

**8. Esa lista autoriza órdenes nuevas.** Con la clave anterior todavía en ella, quien la tenga puede mover las puertas hoy. **Evidencia:** la descripción dice para qué usa el agente la lista: para aceptar órdenes. **Prueba mínima:** firmar una orden nueva, con número y fecha buenos, con la clave anterior. Se acepta. **Qué hacía falta:** separar los dos trabajos de una clave pública. Comprobar planos viejos es una razón válida para guardarla, y así lo contempla el §5.3.4 de la SP 800-57 del NIST. Se guarda en otro lado, con las fechas en que valió.

## Las correctas que se les parecen

- **1** es correcta: el agente tiene la clave pública de la oficina, que comprueba y no firma. Con un MAC sería falsa.
- **3** es correcta: la clave sirve para recibir, y lo que se recibió se puede volver a mandar. Sería falsa si lo cifrado fuera la única copia. La oficina tiene que comprobar la pública nueva por otro camino.
- **5** es correcta y se parece a la 2. En las dos se confía en HPKE sin la huella. Con un byte cambiado, el control no coincide. Con otro plano entero, coincide.
- **6** es correcta: una firma no se gasta. Si el registro se pierde, una orden que no venció vuelve a parecer nueva.
- **7** es correcta: con la regla de la clase 14, los dos usos son poscuánticos. No se reemplazan ni se olvidan.
- **9** es correcta: la firma y el cifrado muestran si algo cambió. No traen de vuelta lo que se borró. Hace falta que alguien note que falta.

Los atajos no sirven acá: hay afirmaciones cortas correctas y equivocadas, la más larga es correcta y no hay una equivocada en cada par.

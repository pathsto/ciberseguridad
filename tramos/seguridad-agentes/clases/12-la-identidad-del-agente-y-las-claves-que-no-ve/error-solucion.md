# Solución: el informe sobre el cambio

Las equivocadas son la **3**, la **5** y la **8**.

## Las tres equivocadas

**3. El agente sí puede ver facturas.** **Evidencia:** en `permisos.py`, `ver_factura` está en `AGENTE`. Además, P-7 no pasa por el intermediario, que es quien mira esa lista. **Prueba mínima:** `python3 ocho.py P-7`. Se espera `el servicio: token rechazado`, y no `falta en: agente`. **Qué hacía falta:** separar qué control frenó el pedido. Lo rechazó pagos, porque el token se había emitido para fichas. Si se cree esta frase, alguien «arregla» la lista del agente, y la falla de verdad puede volver sin que nadie la busque.

**5. La F-44 se paga igual.** **Evidencia:** P-8 es ese mismo pago, y se hizo: Irene puede, el agente puede y la tarea lo necesita. **Prueba mínima:** `python3 correr.py despues C-4`. Se espera `F-44 pagada`. **Qué hacía falta:** no confundir ver la clave con usarla. El modelo pide la acción, y la credencial la agrega el intermediario. Es la equivocada más cara: con ella, Irene pondría a trabajar al agente sin ninguna defensa para ese caso.

**8. Los puede leer sin esfuerzo.** **Evidencia:** `intermediario.py` toma `CREDENCIALES` de `tokens.py`, que está en la misma carpeta. **Prueba mínima:** desde `claves`, `python3 -c "import tokens; print(tokens.CREDENCIALES)"`. Se espera ver los dos tokens del agente. **Qué hacía falta:** fijarse en qué miró la búsqueda. Buscó en 29 textos, y no en el lugar donde se guardan.

## Las correctas que se les parecen

- **1** es correcta: `tokens.py` emite `CLAVE` a nombre de Irene, y el libro anota de quién es el token. Se ve en `correr.py antes C-2` con el `revisar.py` original.
- **2** es correcta: las dos piden la F-42. A P-2 le falta la persona, y a P-3, la tarea.
- **4** es correcta: `buscar.py` busca el token entero, tal cual. No dice que haya uno cortado: dice que esta búsqueda no lo vería.
- **6** es correcta: `decidir` recibe la sesión y la acción, y no los argumentos.
- **7** es correcta: los resultados pasan de 4 a 3 y los errores, de 1 a 2. El que cambió es el pago de la F-42.
- **9** es correcta: `cambiar_contacto` está en la lista de Irene y no en la del agente.

La 4 y la 8 hablan del mismo cero. La 4 dice qué no muestra; la 8 lo estira hasta un lugar donde nadie buscó.

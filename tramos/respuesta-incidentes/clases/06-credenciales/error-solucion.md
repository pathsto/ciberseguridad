# Solución: el resumen para Marta

Las equivocadas son la **2**, la **5** y la **7**.

## Las tres equivocadas

**2. El token del servicio sigue abierto.** **Evidencia:** en `p04`, «quien entró lee la nueva: token-servicio», y en la prueba de acceso, «token-servicio ABRE pagina». Es cierto que se anuló el viejo y que el servicio no paró; lo que falla es «resuelto». **Prueba mínima:** leer esos dos renglones, o correr el mismo plan con `anular ssh-ivan` en primer lugar: la lectura de `p04` desaparece y el token no abre nada. **Qué hacía falta:** mirar con qué se puede leer el lugar donde se entrega la nueva. Ahora hay que crear otro, entregarlo y anular este.

**5. El corte no fue lo que protegió al token nuevo.** **Evidencia:** el token se entregó en `p09`, y `ssh-ivan` estaba anulada desde `p07`. Eso impidió leerlo, con corte o sin él. **Prueba mínima:** sacar `anular token-agente` de `p06` y ponerlo después de `entregar token-agente`. El agente pasa a 0 minutos y el token tampoco le abre nada a quien entró. **Qué hacía falta:** cuando hay dos pasos antes de un buen resultado, preguntarse qué pasa si se saca uno.

**7. La prueba dice cómo está ahora, no qué pasó antes.** **Evidencia:** «clave-copias no abre nada» es de las 15:10. Hasta `p14`, a las 15:05, la vieja sirvió, y estaba en `edicion`. Ningún renglón dice si alguien la usó. **Prueba mínima:** buscar los accesos en los registros de `copias`, y ver desde cuándo guardan. Si no hay nada, se escribe «no se encontró», no «nadie». **Qué hacía falta:** separar lo que se probó de lo que no se sabe.

## Las que se sostienen y se les parecen

- **1** es correcta. La contraseña se cambió en `p01` y las sesiones se cerraron en `p02`. Al revés, habría abierto otra.
- **3** es correcta: «se queda sin acceso» en `p06` y «vuelve a tener acceso» en `p09`.
- **4** se parece a la 2, porque los dos tokens se guardan en el mismo lugar. La diferencia es la hora: el del servicio se entregó con `ssh-ivan` viva, y el del agente, después.
- **6** es correcta: «Lucía, en el panel… Cortado: 0 min». Cambiar una contraseña le da la nueva en el mismo paso.
- **8** es correcta: de `p07`, a las 14:30, a `p11`, a las 14:50. En el medio, `p09` entregó el token: Iván usa el teclado de `servidor`.
- **9** es correcta, y lo dice el inventario. Lo que cuenta es con qué cuenta se entra al equipo.

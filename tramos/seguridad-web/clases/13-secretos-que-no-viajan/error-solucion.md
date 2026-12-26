# Solución: el informe de cierre

Las equivocadas son la **2**, la **6** y la **8**.

## Las tres equivocadas

**2. Borrar el archivo no borró las versiones anteriores.** La clave se podía leer en `repo` y en `copia`, y el servicio la aceptaba. Además era la que más permitía: bajar la copia completa de la base. **Evidencia:** en la parte 1, `git log -S"tlr_"` mostró el commit que agregó `respaldo.env`, y en la parte 4 el servicio dijo «Aceptada» antes de revocarla. **Prueba mínima:** `git show` con el número del commit que borró el archivo. Se ve la clave entera. **Qué hacía falta para darse cuenta:** separar «no está en los archivos de hoy» de «no se puede leer».

**6. No encontrar dice que ningún renglón tiene la forma que busca la regla.** **Evidencia:** en la parte 3, al mismo detector se le escaparon secretos de la muestra: una clave partida en dos y una escrita en base64. **Prueba mínima:** escribir en un archivo de prueba, que Git siga, `clave = "tlr_" + "…"`, con los 32 caracteres en el segundo texto. El detector no lo marca. Si tu regla encuentra ese, probá con el renglón 10 o con la frase del router. **Qué hacía falta:** preguntarse qué formas conoce. Puede que de verdad no quede ninguno; este resultado no lo prueba.

**8. El registro no es una respuesta.** El recorrido lee lo que la aplicación le contesta a alguien. Lo que anota en un archivo va por otro camino. **Evidencia:** el pedido de un repuesto contestaba una página sin la clave, y al mismo tiempo la escribía en el registro. **Prueba mínima:** volver a poner `clave=%s` en la línea del registro y correr todas las pruebas. La del recorrido pasa y falla `test_el_registro_no_trae_la_clave`. **Qué hacía falta:** mirar qué lee cada prueba. El registro sí está cuidado, y por la otra.

## Las correctas que se les parecen

- **1** es correcta: es el costo de revocar antes de reemplazar.
- **3** es correcta. La parte 6 lo muestra con el mismo comando en las dos carpetas. Son tres y no cuatro, porque `repuestos` nunca entró en Git.
- **4** es correcta, y se parece a la 2 al revés: no estar en Git tampoco quiere decir que nadie la pudo ver.
- **5** habla de algo que está a la vista y no abre nada. `servicio.py probar` dice que no la emitió.
- **7** es correcta: `.gitignore` se ocupa de lo que Git todavía no sigue. `git log --all -- claves.env` no muestra ningún commit.
- **9** es correcta. Lo sostienen la prueba del recorrido, que incluye `turnos.js`, y `pedir_rol` en la ruta nueva.

# Solución: las notas de quien cerró el aviso

Las equivocadas son la **4**, la **7** y la **9**.

## Las tres equivocadas

**4. El buscador nunca miró `exportar`.** Su regla habla de funciones con un parámetro `numero`, y `exportar` no tiene ninguno: lee los números de la dirección, después del `?`. Que no aparezca no dice que esté bien. **Evidencia:** la regla del caso y la definición `def exportar():`. **Prueba mínima:** volver a poner la falla en `exportar` y correr el buscador. La salida es la misma. **Qué hacía falta para darse cuenta:** separar «lo miró y está bien» de «no lo miró».

**7. Ese 404 ya no habla del permiso.** Sin foto, `mostrar` contesta 404 a cualquiera. La prueba de la cuenta ajena pasaría también con la comprobación borrada. **Evidencia:** `mostrar` contesta 404 cuando la reparación no tiene foto. **Prueba mínima:** sacar `buscar_permitida` de `mostrar`, sin cargar la foto, y correr la prueba de la cuenta ajena: sigue pasando. O pedir la foto con Ana, sin cargarla antes: también recibe 404. **Qué hacía falta:** preguntarse qué recibiría quien sí puede.

**9. Una prueba borrada no falla: no corre.** El comando ejecuta las que encuentra. Con una menos, termina en `OK` igual, y cambia solo el número de `Ran`. **Evidencia:** la nota 8 muestra el mismo límite: lo que ninguna prueba mira no se ve en el resultado. **Prueba mínima:** borrar una y correr el comando. **Qué hacía falta:** recordar que la prueba cuida al código, y a la prueba la cuida quien revisa el cambio. Por eso se lee con atención un cambio que toca las pruebas.

## Las correctas que se les parecen

- **1** también es una falsa alarma aceptada, y ahí alguien leyó la función y escribió el motivo.
- **2** es correcta: son dos caminos. Uno hace el pedido; el otro lee el código.
- **3** es correcta: el código de respuesta se arma al final, y para entonces la reparación ya está cancelada. El buscador no lo ve, porque la llamada está.
- **5** es correcta: la comparación pide que alguien decida quién usa cada ruta. Molesta un poco, y para eso está.
- **6** es correcta, y es un límite bien anotado. La matriz prueba una cuenta del mismo rol; para esa ruta no hay. Que un cliente reciba 403 necesita otra prueba.
- **8** es correcta: las cinco fallas eran de otras causas.

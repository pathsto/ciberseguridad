# Solución: las notas de quien cerró las rutas

Las equivocadas son la **3**, la **5** y la **8**.

## Las tres equivocadas

**3. La regla cuida una ruta, y el dato se escribe desde dos.** `editar` también guarda en la tabla de reparaciones, y los clientes la pueden usar. Con `tecnico_id` entre sus campos editables, Alma asigna por ahí. **Evidencia:** `REGLAS["editar"]` incluye a los clientes, y `COLUMNAS` acepta `tecnico_id` si es un número. **Prueba mínima:** sumar `"tecnico_id"` a los campos del cliente y correr las pruebas. `asignar` con cliente sigue en verde, y falla `campo='tecnico_id', rol='cliente'`: la base cambió. **Qué hacía falta para darse cuenta:** preguntar qué rutas escriben ese dato, no cómo se llama la función.

**5. Una tabla comparada con ella misma no se contradice.** Si alguien escribe por error que `tecnico` ve los costos, la aplicación lo deja y la matriz lo espera. **Evidencia:** lo esperado y lo que hace la aplicación salen del mismo lugar. **Prueba mínima:** armar la matriz desde `REGLAS`, sumar `"tecnico"` a la regla de `costos` y correr las pruebas: pasan todas. Con la matriz escrita aparte, falla `ruta='costos', quien='tecnico'`. **Qué hacía falta:** ver que mantener una sola tabla es cómodo y que avisar de un error en ella necesita otra. La primera mitad de la nota es razonable; la promesa del final no se cumple.

**8. La firma dice que nadie la tocó, no que siga siendo cierta.** El rol de la cookie es el del momento en que entró. **Evidencia:** en la parte 5, con el rol tomado de la sesión, Cora recibió `200` después de que se lo quitaran. **Prueba mínima:** abrir una sesión, cambiar el rol en la base y repetir el pedido con esa misma sesión: `403` leyendo la base, `200` leyendo la sesión. **Qué hacía falta:** buscar un caso en que los dos valores sean distintos. Con sesiones recién abiertas coinciden siempre, y las dos versiones parecen iguales.

## Las correctas que se les parecen

- **1** y **2** describen la misma función desde dos lados, y las dos son ciertas. En la 1, negar por defecto no hace excepciones. En la 2, la respuesta sale antes de llegar a `asignar`.
- **4** separa el permiso sobre la función del permiso sobre el dato. La 3 también habla de dos lugares, pero supone que uno cuida lo que hace el otro.
- **6** es correcta: son dos preguntas distintas, y cada mitad dice qué entra si falta una.
- **7** es correcta y es la contracara de la 8: la sesión sigue abierta, y lo que cambió es el rol que se lee.
- **9** es correcta: `cambia` dice si el valor cambió en la base. Rechazado o ignorado, no cambia.

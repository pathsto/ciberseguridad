# Solución: las notas del tambo

Las equivocadas son la **3**, la **5** y la **8**.

## Las tres equivocadas

**3. La repone el controlador.** **La refuta F1:** el pedido sigue escrito y dice 2. El controlador cuenta una y crea otra, sin que nadie se lo pida. **Prueba mínima:** en `simular.py`, apagar una copia y dar una vuelta. **Qué hacía falta:** distinguir la copia del pedido. Para que quede una sola, se cambia `replicas`.

**5. No nombrarlos no alcanza.** **La refutan F3 y F4:** `probar` da `create` sobre `pods` en `tambo`, y ahí está el secreto. `taller` crea un Pod que lo monta y lo escribe, y lee su registro. Los roles contestan si la API le acepta leer el secreto, y eso sí se lo rechaza. **Prueba mínima:** en un clúster de prueba, con un secreto inventado, crear ese Pod con la cuenta `taller` y leer el registro. **Qué hacía falta:** seguir lo que la cuenta puede crear.

**8. Ese campo no se toma del Pod.** **La refutan F5 y F6:** `carga` no dice `allowPrivilegeEscalation`, que va solo en el contenedor. Falta, y se rechaza. La nota acierta con los otros dos: `runAsNonRoot` y `seccompProfile` sí se toman del Pod. **Prueba mínima:** pasar ese Pod por `mirar.py`. Da `rechazado: allowPrivilegeEscalation`. **Qué hacía falta:** mirar campo por campo dónde va cada uno.

## Las que se sostienen

- **1:** hay dos y se pidieron dos. Un ReplicaSet cuenta copias, y no compara imágenes.
- **2:** la copia nueva sale de la plantilla, que dice `tambo/medidas:3` (F1).
- **4** se parece a la 3, porque las dos hablan de copias nuevas. Esta acierta: salen de la plantilla, y cambiarla no toca las que corren.
- **6** se parece a la 5. La diferencia es F4: un Pod de `taller` vive en `tambo`, solo puede montar secretos de `tambo`, y ninguna cuenta de servicio que pueda usar tiene permisos en `cuentas`.
- **7:** lo que decide es la atadura, y es un RoleBinding de `tambo` (F3).
- **9:** el filtro mira los cuatro campos y nada más (F5). Es el camino de la 5.

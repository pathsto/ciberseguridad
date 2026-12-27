# Las notas del tambo

Caso ficticio. Un tambo, un establecimiento donde se ordeñan vacas, corre en Kubernetes «medidas», un programa que guarda cuánta leche dio cada una. Le pidieron a un asistente unas notas sobre cómo quedó. Las notas están escritas para esta clase. **Tres de las nueve afirmaciones están equivocadas.**

**La ficha:**

> - **F1.** El ReplicaSet `medidas`, en el espacio `tambo`, pide 2 copias con la imagen `tambo/medidas:3`. Nadie más crea ni borra Pods de «medidas».
> - **F2.** Corren `medidas-1` y `medidas-2`. Ayer alguien cambió a mano la imagen de `medidas-2` por `tambo/medidas:3-prueba`. Desde entonces no se cayó ninguna.
> - **F3.** La cuenta `taller` tiene dos ataduras, las dos RoleBinding del espacio `tambo`. Una le da el Role `probar`: `get`, `list` y `create` sobre `pods`, y `get` sobre `pods/log`. La otra le da el ClusterRole `ver-textos`: `get` sobre `configmaps`.
> - **F4.** En `tambo` está el secreto `clave-veterinaria`. En el espacio `cuentas`, `clave-banco`. Ninguna cuenta de servicio de `tambo` tiene permisos en `cuentas`.
> - **F5.** En los dos espacios hay un filtro como el de la clase: exige los cuatro campos, en cada contenedor, y rechaza si falta uno. No mira nada más.
> - **F6.** Alguien quiere sumar el Pod `planilla`. En el Pod están bien `runAsNonRoot` y `seccompProfile`. Su único contenedor, `carga`, dice solo esto: `"capabilities": { "drop": ["ALL"] }`.

> **Notas sobre el tambo**
>
> 1. Hoy corren dos copias con imágenes distintas, y el ReplicaSet no lo va a corregir mientras sigan las dos.
> 2. Si alguien borra `medidas-2`, la copia que la reemplaza sale con `tambo/medidas:3`.
> 3. Si alguien borra `medidas-1`, queda una sola copia hasta que una persona cree otra.
> 4. Para que las copias nuevas salgan con la imagen de prueba, hay que cambiar la plantilla. Las que ya corren siguen como están.
> 5. Ninguno de los dos roles de `taller` nombra secretos, así que no puede conocer `clave-veterinaria`.
> 6. Crear Pods en `tambo` no le deja a `taller` montar `clave-banco`, ni usar una cuenta que pueda leerla.
> 7. `ver-textos` es un ClusterRole, y aun así `taller` lee ConfigMaps en un solo espacio.
> 8. `planilla` entra: lo que `carga` no dice lo toma del Pod, que está bien.
> 9. El filtro no frena un Pod que cumpla los cuatro campos y monte `clave-veterinaria`.

Para cada una que marques como equivocada, escribí **el dato que la refuta** (una línea de la ficha o una idea de la clase) y **la prueba mínima** que lo mostraría, en un clúster de prueba o con los programas de la clase. Para las otras, escribí qué las sostiene. No hace falta correr nada.

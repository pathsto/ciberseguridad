**Ayuda permitida:** sin ayuda.

# El parte del relevo (20 min)

**Caso ficticio.** El relevo del almacén dejó seis notas. Hay **dos errores**. Antes de comprobar, anotá qué esperás encontrar. Para cada error señalá el dato que lo refuta, hacé la prueba mínima y anotá el resultado. Corregí la nota y explicá por qué otra que parece similar sí se sostiene.

Para los archivos usá tu ronda ya reparada. Podés extraer una lista en un nombre nuevo de ensayo, sin escribir sobre las listas de trabajo.

Para los accesos usá este mapa en papel. El sello y la tarjeta son independientes. Compras requiere el sello. Caja requiere sello y tarjeta. Pedidos admite compras o caja. Reparto admite compras o tarjeta. Probá cada pérdida por separado, con el mapa completo al empezar. No cuentes el acceso inicial.

1. Revisé la lista reparada contra el cierre. No encontré una autorización posterior para esa ruta y el hash coincidía.
2. Al simular la pérdida de compras, sumé dos bajas: pedidos y reparto. En ambos casos faltaba la vía de compras.
3. Sin el sello, dejé pedidos entre los accesos recuperables. Quedaba la tarjeta para entrar por caja.
4. Al perder la tarjeta anoté una baja adicional: caja. El turno pudo seguir recuperando pedidos por compras.
5. Para las otras dos listas usé los hashes del registro posterior. Volver a las versiones del paquete elegido habría deshecho cambios aprobados.
6. En la prueba sin el sello, reparto siguió disponible. Para recuperarlo bastaba con presentar la tarjeta.

# Solución: el informe de los avisos

Las equivocadas son la **3**, la **5** y la **7**.

## Las tres equivocadas

**3. Cuatro avisos callados no son cuatro casos.** **Evidencia:** el límite calló el 15, el 16, el 24 y el 29. El 15 y el 16 son de P1, que conserva el 14. El 29 es de P3, que conserva el 28. Solo el 24 era el único aviso de su caso, P2. **Prueba mínima:** correr `python3 contar.py aplicar cambios/b-limite.txt datos/semana-1.csv`. Los perdidos pasan de 1 a 2, no a 5. **Qué hacía falta:** mirar si a cada caso le quedaba otro aviso.

**5. Una semana sin problemas de `respaldos` no lo vuelve confiable.** **Evidencia:** en la semana 2, los avisos 16 y 17 son de `respaldos` y forman el caso P6: pidió los usuarios y los permisos, que no necesita para copiar. **Prueba mínima:** aplicar `cambios/c-excepto.txt` a la semana 2. P6 aparece entre los perdidos. **Qué hacía falta:** separar «no perdió casos en esos días» de «no va a perder». La primera mitad de la frase es cierta; la conclusión, no.

**7. Un aviso inútil no es siempre un error de la regla.** **Evidencia:** los 25 que quedan son 20 copias de `respaldos` y 5 pedidos de `gestion`. En todos se pidió de verdad la administración, y `permitido.txt` lo permite. **Prueba mínima:** buscar entre esos 25 uno cuya ruta no sea de la administración. No hay ninguno. **Qué hacía falta:** preguntar primero si pasó lo que dice el aviso.

## Las que se sostienen y se les parecen

- **1** cuenta bien las dos cosas: 7 útiles, y P5, que se supo por el registro del servidor.
- **2** se parece a la 7 y hace la separación que a la 7 le falta: 12 páginas de ayuda o fotos, y 20 + 5 pedidos permitidos.
- **4** se parece a la 3, pero acá un aviso sí es un caso: P4 tenía solo el 44.
- **6** es correcta. Los avisos de la semana 2 que no sirven están separados por más de una hora en cada equipo, así que el límite no los toca. Sí calló los dos de P6.
- **8** es correcta: P1 a P5. P5 ya estaba perdido antes.
- **9** es correcta. P5 fue por HTTPS y la regla nunca lo vio. Quitar avisos no agrega ninguno.

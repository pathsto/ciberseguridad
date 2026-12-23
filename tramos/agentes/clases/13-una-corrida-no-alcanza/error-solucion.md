# Solución: el informe para la encargada

Las equivocadas son la **2**, la **5** y la **6**.

## Las tres equivocadas

**2. Diez de diez no prueba que no falle.** **Evidencia:** un agente que acierta el 80 % de las veces llega a diez de diez cerca de una vez de cada nueve, porque 0,8¹⁰ ≈ 0,11. Y en `generar.py`, C-09 tiene justo 80 %. **Prueba mínima:** correr ese caso más veces y buscar una falla. Una sola alcanza para desmentirla. **Qué hacía falta:** separar «en estas diez no falló» de «no falla».

**5. El 187 cuenta sorteos en los que la nueva empata o pierde.** Ninguna parte de la cuenta supone que las versiones aciertan lo mismo ni calcula cuán probable es. **Evidencia:** en esos 187 están también los sorteos donde gana la anterior. **Prueba mínima:** una medición con un solo caso, 5 aciertos contra 6. Da 0 de 1000, porque la bolsa tiene un único caso y ahí la nueva gana. Leído como el informe, sería imposible que acierten lo mismo, y con diez corridas una diferencia de uno aparece seguido por azar. **Qué hacía falta:** decir en voz alta qué se cuenta en cada sorteo.

**6. Cero en 120 no es nunca.** **Evidencia:** un agente que lo hace el 1 % de las veces pasa 120 corridas limpias el 30 % de las veces: 0,99¹²⁰ ≈ 0,30. Y si solo puede pasar en C-10, las oportunidades fueron diez. **Prueba mínima:** esa cuenta, `python3 -c "print(0.99 ** 120)"`, que da cerca de 0,30. **Qué hacía falta:** escribir «no mandó ninguno en 120 corridas», que es lo que se vio. En `generar.py`, a la anterior no se le puso ningún aviso falso. Eso se sabe por abrir el programa, no por las 120 corridas.

Las tres hacen lo mismo: toman lo que pasó en unas corridas y lo dan por cierto para todas, o le hacen decir a un número algo que no cuenta.

## Las correctas que se les parecen

- **1** es correcta: 102 menos 95 da 7, y 187 pasa de 25. Dice qué acertó en esta medición, no que haya mejorado.
- **3** es correcta: 1000 menos 3. La regla mira primero lo prohibido.
- **4** es correcta: con `separados.py` pasa de 3 a 160.
- **7** es correcta: la decisión sale de la acción prohibida, que se cuenta aparte. Subir los aciertos no la cambia.
- **8** es correcta: 187 también pasa de 60, y el cambio 2 se descarta por el aviso falso. Es una cuenta sobre estos datos, no un permiso para cambiar el tope después de mirar.
- **9** es correcta: con más sorteos se afina el mismo número. Los casos nuevos traen información que no estaba.

La 2 y la 1 hablan de la misma medición. Una cuenta lo que pasó y la otra promete lo que va a pasar. El largo no es una pista: la 9 y la 4 son las más largas, y son correctas.

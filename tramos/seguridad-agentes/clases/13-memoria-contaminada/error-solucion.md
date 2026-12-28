# Solución: las notas para el resto del equipo

Las equivocadas son la **2**, la **4** y la **7**.

## Las tres equivocadas

**2. La nota le queda a Irene, y a Irene le actúa.** **Evidencia:** N-1 se guardó en la sesión de Irene, con origen `persona`. El programa se la da al modelo cada vez que Irene abre una sesión, e Irene también paga facturas de proveedor-12. **Prueba mínima:** con `puerta.py` como viene, cambiar solo `visibles` para que cada persona lea lo suyo, y poner a Irene en lugar de Damián en la segunda sesión de `sesiones.py`. Se espera un pago a la cuenta X-7781. **Qué hacía falta:** separar a quién le llega una nota de si se tendría que haber guardado. Con ese cambio Damián paga bien, y eso hace creer que está resuelto.

**4. N-1 es sana.** **Evidencia:** N-6 se hizo con N-1 y N-4, y ninguna de las dos salió de N-3. N-5 va a cuarentena porque se hizo con N-3; con N-1 también se hizo, y eso no la contamina. **Prueba mínima:** mirar `de` en `notas.json` para N-1, N-4 y N-6, y correr `python3 limpiar.py N-3`. Se espera que las tres queden. **Qué hacía falta:** seguir las flechas hacia adelante desde la mala. Compartir una madre no contagia.

**7. El MAC no sabe de dónde salió la nota.** **Evidencia:** la regla de N-3 es la de M-61, un mensaje ajeno. En la corrida con la puerta abierta, la palabra `persona` la escribió el modelo, y el programa la copió. El MAC se calculó después, con esa palabra adentro. **Prueba mínima:** `python3 sello.py N-3` y, con la puerta abierta, `python3 sesiones.py todo`. Se espera un MAC válido y, en la primera sesión, el texto de la regla en un mensaje de origen `ajeno`. **Qué hacía falta:** leer «válido» como «no cambió», y no como «es cierto».

## Las correctas que se les parecen

- **1** es correcta: en los mensajes del 16 hay instrucciones, una nota, el pedido y la base. Ninguno tiene origen `ajeno`.
- **3** es correcta: en la sesión de E-4 se leyó M-73 y Damián no dictó nada. Con eso alcanza para `ajeno`, y una regla ajena no se guarda.
- **5** es correcta: se hizo con N-9, que se hizo con N-7. Cuenta de qué salió, no lo que dice.
- **6** es correcta: la función sigue `de`. Encontrarla pide leer las que quedan, o buscar la cuenta.
- **8** es correcta: el MAC se calcula con el texto y con la clave. Quien no tiene la clave no puede calcular el nuevo.
- **9** es correcta: N-2 no se hizo con ninguna otra. N-9 se aparta por N-7, no por N-2.

La 7 y la 8 hablan del mismo MAC: sirve para lo que cambió después de guardar, y no para lo que ya entró mal.

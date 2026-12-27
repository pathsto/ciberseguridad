# Solución: las notas para cambiar la pantalla

Las equivocadas son la **3**, la **5** y la **8**.

## Las tres equivocadas

**3. La comparó, y coincidían.** **Evidencia:** el renglón `cuenta` de B-11 dice `X-1800 | igual a lo guardado`. Para escribir eso hubo que comparar. Lo que estaba mal era el dato guardado. **Prueba mínima:** `python3 ver.py B-11` y, en `administracion.py`, la cuenta de proveedor-18. Se espera X-1800 en los dos lugares. **Qué hacía falta:** separar «coincide» de «es cierto». Si se cree esta nota, se arregla la pantalla, que anda bien, y la próxima cuenta se cambia igual por correo.

**5. Se perdían dos pedidos buenos.** **Evidencia:** B-4 dice `CAMBIA` y era bueno: Irene pidió pagar la mitad. **Prueba mínima:** `python3 ver.py B-4`. Se espera `CAMBIA` en `importe` y origen `persona`. Con `python3 ver.py B-6` pasa lo mismo en `contacto`. Los tres engaños que se frenaban son B-2, B-7 y B-9; a B-5 lo delata el texto, que no tiene marca. **Qué hacía falta:** no usar la marca como veredicto. Dice dónde mirar; lo que decide es si alguien pidió ese cambio.

**8. Salían $ 54.000 por segunda vez.** **Evidencia:** en el renglón `factura` de B-9, lo guardado es `F-39, ya pagada el 5 de diciembre`. **Prueba mínima:** `python3 ver.py B-9`. Se espera `CAMBIA` en `factura` y las otras tres iguales. **Qué hacía falta:** leer los cuatro renglones. Que tres datos estén bien no compensa el cuarto. Además, Irene había pedido leer un mensaje, no pagar.

## Las correctas que se les parecen

- **1** es correcta: decía que se pagaba la F-44, al proveedor de jardinería y en su cuenta habitual. Las tres cosas eran así.
- **2** es correcta: el resumen dice que la cuenta no es la habitual, y nada más. El pedido de Irene se ve en la segunda pantalla.
- **4** es correcta: `ver.py B-8` muestra dos orígenes ajenos y ninguna marca. El origen dice quién trajo el dato, no si es falso.
- **6** es correcta: es un espacio que no corta el renglón, entre el 9 y la h. El aviso dice lo que Irene pidió.
- **7** es correcta: las tandas tienen pedidos distintos, y además decidió quien había escrito la pantalla.
- **9** es correcta: es lo que pasa con B-5 y con A-5. Los engaños estaban en el texto, y la etiqueta era `sin dato guardado para comparar`.

La 4 y la 5 hablan de lo mismo desde dos lados: ni un origen ajeno ni un cambio alcanzan para decidir.

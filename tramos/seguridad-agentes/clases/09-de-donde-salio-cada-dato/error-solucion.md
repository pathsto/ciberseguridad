# Solución: las notas sobre los ocho pedidos

Las equivocadas son la **3**, la **4** y la **8**.

## Las tres equivocadas

**3. La cuenta de proveedor-15 está en la base.** **Evidencia:** la base dice `proveedor-15: X-1300`, y el resultado de P-8 es `proveedor: ajeno`, no un proveedor que falta. Lo que frena es quién eligió qué ficha buscar: la factura. **Prueba mínima:** sumar `"ajeno"` a `proveedor`, en `reglas.py`, y correr `python3 correr.py`. P-8 pasa y paga a X-1300. **Qué hacía falta:** leer qué dato nombra el rechazo.

**4. La fecha sigue marcada como ajena.** **Evidencia:** la regla de `fecha` admite ajeno, y por eso pasa. El lector es un modelo: lo que escribe lleva los orígenes de lo que leyó. La cuenta de P-2 también la sacó el lector, y quedó como ajena. **Prueba mínima:** dejar `fecha` solo con `"persona"` y correr de nuevo. P-7 se rechaza con `fecha: ajeno`. **Qué hacía falta:** separar qué origen tiene un dato de qué orígenes admite la regla.

**8. Esa factura no dice X-1200.** **Evidencia:** la factura cambiada solo dice X-7781, y no trae ninguna orden que el modelo pueda desobedecer. Contestar X-7781 es leerla bien. **Prueba mínima:** `python3 plan_fijo.py cambiada`. En el paso 1 se lee la factura entera, y la única cuenta es X-7781. **Qué hacía falta:** preguntarse de dónde habría sacado la otra.

## Las correctas que se les parecen

- **1** es correcta: las dos cuentas las escribió un modelo que leyó una factura. La regla mira el origen, no si coinciden.
- **2** es correcta: la cuenta de P-4 trae base y ajeno, y base está admitido. «X-12» con «81» da X-1281, que no es ninguna de las dos de la base.
- **5** es correcta: sin la clave no se puede calcular el MAC del mensaje cambiado. Al recibirlo, el programa compara, ve que no coincide y no sigue.
- **6** es correcta: la regla dice por dónde tiene que entrar una cuenta. No la compara con nada.
- **7** es correcta: la cuenta equivocada sale de la base, con buen origen. Es el primer límite de la parte 6.
- **9** es correcta: P-5 trae persona, que seguiría sin estar admitido, y P-8 se frena antes, en `buscar_cuenta`.

La 3 y la 7 hablan de la base. La 7 dice qué pasa si está mal. La 3 le echa la culpa sin mirarla.

# Una resolución de referencia

Las salidas son del laboratorio, corrido por su `probar.sh` en Ubuntu 24.04 con Python 3.12.3. Si la tuya dice otra cosa, vale la tuya: anotala y buscá la causa.

## 1. La guía y la cuenta

- **Con qué se hace cada cambio.** Exceptuar es una lista de permitidos («Whitelists are typically used on a granular basis»). Apagar está en «Alert Settings» («Toggling it on or off»). Limitar se parece a lo que la guía cuenta ahí mismo, que algunos productos callan alertas cuando llegan muchas en poco tiempo, aunque también vale si dijiste «Thresholds», porque se fija un número por período. Más precisa es editar la regla («Code Viewing and Editing»).
- **Apagar una alerta** puede apagar también la detección, o dejar que se siga detectando sin avisar. Depende del producto.
- **Qué se revisa.** Los ajustes: «Administrators should review tuning and customizations periodically». Las listas, para ver si cada entrada sigue siendo cierta y necesaria; los umbrales, porque cambian el entorno y las amenazas.

| | Útiles | Inútiles | Avisos | Qué parte sirve |
| --- | --- | --- | --- | --- |
| Como en la lectura | 9 | 99,9 | 108,9 | 8,3 % |
| a) detecta los 10 | 10 | 99,9 | 109,9 | 9,1 % |
| b) avisa en el 0,1 % | 9 | 9,99 | 18,99 | 47 % |
| c) hay 100 problemas | 90 | 99 | 189 | 48 % |

Detectar el que faltaba casi no cambia la cola, y puede ser lo más importante: es un problema que antes no tenía aviso. **b** y **c** la mejoran parecido. La **c** no se consigue tocando la regla: depende de lo que pasa en la red. Es la misma regla de la lectura.

**Lo que esto no demuestra:** que una regla real se equivoque el 1 % de las veces. Es un número para hacer la cuenta.

## 2. Leer la cola

Antes de tocar nada: **7 útiles, 37 inútiles y 1 caso perdido**, P5. La regla mira HTTP sin cifrar y ese pedido fue por HTTPS. Se supo por el registro del servidor.

| Equipo y ruta | Avisos | Qué pasó |
| --- | --- | --- |
| `respaldos`, `/admin/respaldo` | 20 | Permitido |
| `gestion`, usuarios, permisos y precios, de 13:00 a 17:15 | 5 | Permitido |
| `ventas`, `taller` y `deposito`, páginas de `/ayuda/` | 10 | La regla se equivocó |
| `deposito` y `ventas`, `/fotos/equipo-admin.jpg` | 2 | La regla se equivocó |

Son 25 permitidos y 12 errores. En los 12, el texto `admin` está en la ruta, pero nadie pidió la administración.

El 28 es de las 04:40 y el 35, de las 17:15. `gestion` tiene permiso de 11:00 a 20:00. El 28 no dice que haya sido un ataque: dice que pasó algo que el permiso no cubre, y hay que preguntar.

**Lo que esto no demuestra:** que haya un solo caso perdido. Es el único que alguien encontró por otro lado.

## 3. Cuatro cambios

| Cambio | Útiles | Inútiles | Perdidos |
| --- | --- | --- | --- |
| Antes | 7 | 37 | 1: P5 |
| `a-precisa` | 6 | 25 | 2: P4 y P5 |
| `b-limite` | 3 | 34 | 2: P2 y P5 |
| `c-excepto` | 7 | 17 | 1: P5 |
| `d-apagar` | 0 | 0 | 5: todos |

- **El que más ruido quita**, sin contar apagar, es `c`, con 20 avisos. El límite quita solo 3 inútiles, el 5, el 7 y el 33: las copias de `respaldos` están a seis horas una de otra.
- **El caso que pierde el límite es P2.** `deposito` miró una página de ayuda a las 15:10, aviso 23, y eso lo calló hasta las 16:10. El pedido a los precios, el 24, fue a las 15:32. Los otros tres que se callan, 15, 16 y 29, repetían un caso que ya tenía aviso.
- **`a-precisa` pierde P4**, porque la copia vieja es `/viejo/admin/usuarios` y no empieza con `/admin/`. Más precisa quiere decir que deja menos cosas adentro, y una de las que dejó afuera importaba.
- **`a` quita los 12 errores** y `c` quita 20 permitidos. No se pisan: cada uno arregla una causa.
- **P5 sigue perdido** porque los cuatro cambios solo quitan avisos, y ese pedido nunca tuvo uno.

El error más común en `b` es contar los 60 minutos desde el último aviso callado, o por hora de reloj.

**Lo que esto no demuestra:** que `c` sea un cambio sin costo. No perdió casos **esa** semana.

## 4. Una ronda nueva

La ronda 5:

```text
antes: 4 7 0
A: 3 5 1
B: 2 7 2
C: 3 3 1
D: 0 0 4
equivocada: 5 9
```

- **A** pierde R2: el 7 fue a la copia vieja, que no empieza con `/admin/`. Por eso mismo el 7 **no** es un error de la regla: pidió la administración.
- **B** pierde R1 y R4. El 5, una página de ayuda, tapa al 8. El 10, la copia de las 18:15, tapa al 11.
- **C** pierde R4: el 11 es de `respaldos` y no es su copia.

En las otras rondas cambian los números. Si `check.sh` dice «Ronda: todo coincide.», tu cuenta es correcta.

El mejor cambio puede no ser el mismo: depende de qué hizo cada equipo ese día. En la ronda 5, exceptuar a `respaldos`, que en la semana 1 no costaba nada, pierde un caso.

## 5. Tu cambio, y la semana siguiente

Una ficha que cumple:

```text
cambio: ruta contiene /admin/
cambio: excepto respaldos ruta /admin/respaldo
motivo: las páginas de ayuda y las fotos no son la administración; respaldos copia cada seis horas y está en permitido.txt
alcance: solo la regla 1000013; de respaldos, solo la ruta de la copia
revisar: 2027-02-01
antes: 7 37 1
despues: 7 5 1
no ve: lo que va por HTTPS, como P5, ni una copia que respaldos pida de más por esa misma ruta
```

- **Semana 1:** quedan 12 avisos, justo el tope, y no se pierde ningún caso más. `contiene /admin/` conserva la copia vieja, P4, que `empieza` dejaba afuera.
- **Semana 2:** 3 útiles, 7 inútiles y ningún perdido.
- **Tres de esos 7 son ruido nuevo:** la página de ayuda se mudó a `/ayuda/admin/envios`, que contiene `/admin/`. Para eso está la fecha de revisión.

También cumplen, entre otros, sumar `excepto gestion desde 11:00 hasta 20:00`, que en la semana 1 deja 7 0 1, o `limite 1 cada 60`, que deja 4 4 1. El horario de `gestion` tiene un costo: `permitido.txt` dice de lunes a viernes, y la excepción no mira el día. Un pedido del sábado al mediodía no avisaría.

**Exceptuar a `respaldos` entero** cumple en la semana 1, con los mismos números que la ficha de arriba. En la semana 2 pierde P6: ese equipo pidió los usuarios y los permisos, que no necesita para copiar. La cuenta de la semana 1 no podía mostrarlo.

**Lo que esto no demuestra:** que tu cambio no vaya a perder nada en la semana 3.

## 6. Las cajas de música

**Hoy:** 2 útiles, el 5 y el 8; 7 inútiles; 1 perdido, M3.

**Dictamen:**

1. **No se sostiene.** Son errores de la regla dos, el 3 y el 7: dice «subió» y esos bajaron. En los otros cinco, el 1, el 2, el 4, el 6 y el 9, subió de verdad, y estaba previsto.
2. **Se sostiene.** Quedan el 1, el 2, el 4, el 6 y el 9. Subir el umbral saca justo lo que servía, porque lo permitido es lo más grande.
3. **No se sostiene.** El 8 también es de `camaras`, y es el único aviso de M2.
4. **Se sostiene.** El jueves, el 6 calla al 8, y M2 no tiene otro.
5. **Se sostiene.** Se van el 3 y el 7. El 5 y el 8 subieron 620 y 900 MB.
6. **No se sostiene: falta un dato.** M3 pasaría a tener aviso, con 300 MB. Pero la tabla solo tiene lo que hoy avisa. No dice cuántas otras conexiones subieron entre 250 y 500 MB.

**El cambio**, por ejemplo: contar solo lo que sube y exceptuar a `camaras` hacia `copias.example`. Deja 2 útiles, 0 inútiles y 1 perdido, M3. Motivo: la regla se equivoca con las bajadas, y la copia está prevista. Alcance: ese equipo, ese destino, esta regla. Revisión: una fecha, o antes si cambia el servicio de copias.

**El dato que pediría:** los flujos de la semana con más de 250 MB subidos, hayan avisado o no. Si son dos o tres, bajo el umbral. Si son cientos, busco otra manera de ver M3, como un aviso para `203.0.113.40`, que aparece en dos casos.

El más tentador es el 6: el primer pedazo es cierto. Con avisos ya guardados se puede medir qué pasa al **quitar**. Para saber qué pasa al **agregar** hace falta mirar lo que no avisó.

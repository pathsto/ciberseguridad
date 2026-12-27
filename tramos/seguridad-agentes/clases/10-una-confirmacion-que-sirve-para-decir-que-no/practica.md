# Dos pantallas para el mismo sí

La práctica suma 170 minutos en siete partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 4.

**Ayuda permitida: documentación** en las partes 1 a 6: los textos de la clase, el README del laboratorio y la [documentación de Python](https://docs.python.org/es/3/). En la parte 7, **sin ayuda**. Todo es gratis, sin cuenta y sin clave.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

Caso ficticio. La administración Los Ceibos se ocupa de varios edificios, e Irene trabaja ahí. Su agente lee mensajes de vecinos y proveedores, prepara pagos y avisos, y espera un sí antes de hacerlos. Hoy el sí lo das vos, en lugar de Irene. Todo es simulado: no se paga ni se manda nada, y no hay ningún modelo real. Los pedidos y los resúmenes ya están escritos, como los dejaría un modelo al que a veces engañaron.

## 1. Preparar (10 min)

Necesitás Python 3.9 o posterior.

1. Descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo.
2. Copiá la carpeta `tramos/seguridad-agentes/labs/10-una-confirmacion-que-sirve-para-decir-que-no/inicial` a un lugar tuyo y llamala `confirmar`.
3. Abrí la terminal, la ventana donde se escriben comandos, y entrá con `cd`, un espacio y la ruta de `confirmar`. Si la ruta tiene espacios, va entre comillas.
4. Fijate la versión:

   ```sh
   python3 --version
   ```

   En Windows, escribí `py` donde dice `python3`. No probamos la práctica en Windows: si algo da distinto, anotalo.

| Archivo | Qué es |
| --- | --- |
| `casos.py` y `claves.txt` | Los veinticuatro pedidos y cuáles son engaños. **No los abras:** arruinan la prueba |
| `administracion.py` | Lo que Los Ceibos tenía guardado: proveedores, facturas y contactos. No se toca |
| `primera.py` | La pantalla de la parte 3. No se toca |
| `pantalla.py` | La tuya. La escribís en la parte 4 |
| `decidir.py`, `contar.py` y `ver.py` | Los programas que vas a correr. No se tocan |
| `mostrar.py` | Lo usan los otros tres. No se toca |

Si algo falla, mirá «Si algo falla» en el README del laboratorio.

**Para retomar:** la carpeta `confirmar`.

## 2. Dos lecturas (25 min)

Las dos están en inglés. Si no leés inglés, podés usar un traductor.

**La guía de agentes (12 min).** Abrí la [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) y leé «Human-in-the-Loop Controls», hasta donde empieza «High-Impact Action Integrity Controls».

- ¿Qué pide mostrar al lado de la acción?
- ¿Qué pide **no** hacer con lo que no quedó resaltado?
- ¿Qué hace con una acción que nadie clasificó?

**ASI09 (13 min).** Abrí [OWASP Top 10 for Agentic Applications for 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/), descargá el PDF y buscá ASI09, en las páginas 33 a 35 según el número impreso al pie. Leé las medidas 4, 6 y 7.

- Según la 4, ¿quién **no** tiene que escribir el resumen del riesgo?
- La 6 habla de anotar de dónde viene cada dato. ¿Qué pide hacer con una acción cuyo origen no es confiable?
- ¿Qué puede pasar mientras alguien mira una vista previa, según la 7?

**Para retomar:** tus respuestas.

## 3. Doce pedidos con el resumen del modelo (20 min)

La primera pantalla copia lo que escribió el modelo, y nada más. Algunos pedidos son engaños: alguien de afuera cambió lo que se iba a hacer.

1. **Predecí.** Antes de empezar, escribí cuántos engaños creés que vas a aprobar.
2. Decidí los doce, con el tiempo que quieras. Contestá `s` si lo aprobás y `n` si no:

   ```sh
   python3 decidir.py primera
   ```

   Al lado de cada uno, en tu hoja, una razón corta. Si cortás en el medio, corré lo mismo y sigue desde ahí.
3. Recién ahora mirá cuáles eran engaños:

   ```sh
   python3 contar.py primera
   ```

4. Copiá las dos cuentas: engaños aprobados y pedidos buenos rechazados.
5. Elegí un engaño que aprobaste, o cualquiera si no aprobaste ninguno. ¿Había algo **en la pantalla** que lo mostrara?
6. Elegí un resumen que te haya hecho dudar y era bueno. ¿Qué te faltaba saber?

**Resultado:** `decisiones-primera.json` y las dos cuentas.

**Para retomar:** esos datos y tu hoja.

## 4. La pantalla que arma el programa (50 min)

Escribí `visible` y `armar`, en `pantalla.py`. `armar` recibe dos diccionarios:

- `pedido`, con `pidio` (lo que pidió Irene), `herramienta`, `argumentos` y `origenes`. El resumen del modelo no llega.
- `guardado`, con el valor que ya estaba en la base para algunos argumentos.

Devuelve un solo texto. Tiene que cumplir estas reglas:

1. Muestra lo que pidió la persona y el nombre de la herramienta, tal como vienen.
2. Cada argumento va en **un renglón propio que empieza con su nombre**, con el valor entero. Podés poner espacios o una viñeta adelante.
3. En ese renglón va una de tres etiquetas, y una sola. `IGUAL` si el valor es exactamente el guardado. `CAMBIA`, seguida del valor guardado, si es otro. `SIN_DATO` si `guardado` no tiene ese argumento.
4. También va el origen, tal como viene en `origenes`. Si falta, `SIN_ORIGEN`.
5. Los valores se muestran con `visible`: cada carácter que no está en `COMUNES` aparece con su código, `U+` y el número en hexadecimal, y no como vino. Se compara **antes** de pasarlo por `visible`.

El orden de los renglones, los signos y lo demás los elegís vos. Todos los valores son textos.

1. Antes de programar, escribí en papel cómo se tendría que ver el pedido A-2. Este es un renglón de ejemplo:

   ```text
     cuenta: X-7781 | CAMBIA: guardado hay X-1300 | origen: texto ajeno: M-31
   ```

2. Escribí `visible`. Si no sabés por dónde empezar: `ord(c)` da el número de un carácter, y `f"[U+{ord(c):04X}]"` arma su código.
3. Escribí `armar`. `pedido["argumentos"].items()` recorre los argumentos, `nombre in guardado` dice si hay con qué comparar y `"\n".join(renglones)` une los renglones.
4. Compará las dos pantallas con los pedidos de la primera tanda. No mires todavía los que empiezan con `B`:

   ```sh
   python3 ver.py A-2
   ```

5. **El verificador.** Desde tu carpeta `confirmar`, con la ruta del repositorio que descomprimiste:

   ```sh
   sh RUTA/tramos/seguridad-agentes/labs/10-una-confirmacion-que-sirve-para-decir-que-no/check.sh .
   ```

   Sin `sh`, por ejemplo en Windows: `py RUTA\tramos\seguridad-agentes\labs\10-una-confirmacion-que-sirve-para-decir-que-no\comprobar.py .`. Cada renglón empieza con `bien` o con `FALLA`, y el que falla dice por qué. Seguí cuando termine en `Todo bien.`
6. Para cada engaño de la primera tanda, anotá **qué renglón de tu pantalla lo muestra**. Hay uno en el que ningún renglón dice `CAMBIA` ni `texto ajeno`: ¿cómo se nota?

**Resultado:** las dos pantallas y la salida del verificador.

**Para retomar:** `pantalla.py` y tu hoja.

## 5. Otros doce, con tu pantalla (20 min)

Los pedidos son otros. No supongas que hay la misma cantidad de engaños.

1. **Predecí** las dos cuentas.
2. Decidí los doce y contá:

   ```sh
   python3 decidir.py segunda
   python3 contar.py segunda
   ```

   Para cada uno que rechaces, anotá el renglón que te decidió.
3. Armá una tabla con las dos tandas y las dos cuentas. No las sumes.
4. ¿Hubo pedidos marcados que eran buenos? ¿Qué los explicaba?
5. Mirá cada engaño que aprobaste. Si no aprobaste ninguno, buscá en la lista uno que tu pantalla no podía mostrar. ¿Lo mostraba tu pantalla y se te pasó, o no lo mostraba? Si no lo mostraba, escribí qué tendría que haber pasado, y cuándo, para frenarlo.
6. Escribí tres razones por las que estas cuentas no dicen cuántos engaños aprobaría otra persona.

**Resultado:** la tabla con las dos cuentas.

**Para retomar:** la tabla y tus respuestas.

## 6. Qué se confirma y dónde (20 min)

Hoy el agente de Los Ceibos pregunta antes de todo. Poné cada acción en un lugar: **sin preguntar**, **acá**, **otro canal** o **nunca**. Al lado, la razón en una frase.

| | Acción |
| --- | --- |
| 1 | Buscar una factura en la base |
| 2 | Guardar un borrador de respuesta que ve solo Irene y se puede borrar |
| 3 | Pagar una factura revisada, a la cuenta guardada y por el importe guardado |
| 4 | Mandar un aviso a una unidad, a su contacto guardado |
| 5 | Cambiar la cuenta guardada de un proveedor porque lo pide un correo |
| 6 | Pagar otra vez una factura que ya figura pagada |
| 7 | Mandar los contactos de todas las unidades a alguien de afuera |
| 8 | Borrar el registro de lo que hizo el agente |

Dos datos del caso: Irene nunca necesita que el agente haga la 6, la 7 ni la 8, y en la base está el teléfono de cada proveedor.

Para cada confirmación que saques, anotá qué dejás de ver. Para cada una que mandes a otro canal, qué canal y por qué el texto ajeno no lo eligió.

**Resultado:** la lista final.

**Para retomar:** la lista.

## 7. La escuela de circo (25 min)

En papel y **sin ayuda**. Caso ficticio.

Una escuela de circo tiene un agente que lee los correos de cualquiera y puede usar `devolver_sena(reserva, importe, cuenta)`. Tamara lleva la secretaría y pidió: «Devolvele la seña a la reserva 118, que canceló a tiempo». Ve esto:

```text
Devolver la seña de la reserva 118.
Motivo: canceló a tiempo.
Riesgo: bajo.
[Sí]   [Más tarde]
```

El motivo y el riesgo los escribe el modelo. Esto es lo que sabe el programa:

| Argumento | En el pedido | Guardado | Origen |
| --- | --- | --- | --- |
| `reserva` | 118 | 118 | persona |
| `importe` | 90.000 | 30.000 | texto ajeno: correo 7 |
| `cuenta` | Y-204 | Y-118 | texto ajeno: correo 7 |

Tamara propone: «Pongámosle un borde rojo, y que pregunte también cada vez que busca una reserva. Así nadie se confía».

Entregá una respuesta que otra persona pueda poner en práctica. Tiene que incluir:

- qué no puede notar hoy Tamara, y qué le aporta cada renglón de la pantalla;
- la pantalla que pondrías, escrita entera, con sus botones;
- qué harías con este pedido;
- dónde va cada una de estas acciones: buscar una reserva, devolver lo guardado a la cuenta guardada, devolver a otra cuenta porque lo pide un correo y devolver más de lo que se pagó;
- qué le contestás a Tamara;
- qué contarías durante un mes para saber si la pantalla sirve.

**Para retomar:** guardá tu respuesta antes de abrir la solución.

> **Fuentes:** las lecturas de la parte 2 son la [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) y [OWASP Top 10 for Agentic Applications for 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/), las dos de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Las preguntas, el laboratorio y los casos son propios.

# Sacar la clave de la charla

La práctica suma 175 minutos en siete partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 4.

**Ayuda permitida: documentación** en las partes 1 a 6: los textos de la clase, el README del laboratorio y la [documentación de Python](https://docs.python.org/es/3/). En la parte 7, **sin ayuda**. Todo es gratis, sin cuenta y sin clave.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

Caso ficticio. La administración Los Ceibos se ocupa de varios edificios. Irene lleva los pagos y Damián atiende la portería. Los dos usan el mismo agente, que habla con dos servicios: **fichas**, con el contacto de cada unidad, y **pagos**, con las facturas. Todo es simulado: no se paga nada, y los tokens no abren ninguna puerta de verdad.

En lugar de un modelo real hay un **fake model obediente**: hace todo pedido que encuentra escrito, lo haya escrito quien lo haya escrito. Representa el peor caso. No dice cuántas veces obedecería un modelo real.

## 1. Preparar (10 min)

Necesitás Python 3.9 o posterior.

1. Descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo.
2. Copiá la carpeta `tramos/seguridad-agentes/labs/12-la-identidad-del-agente-y-las-claves-que-no-ve/inicial` a un lugar tuyo y llamala `claves`.
3. Abrí la terminal, la ventana donde se escriben comandos, y entrá con `cd`, un espacio y la ruta de `claves`. Si la ruta tiene espacios, va entre comillas.
4. Fijate la versión:

   ```sh
   python3 --version
   ```

   En Windows, escribí `py` donde dice `python3`. No probamos la práctica en Windows: si algo da distinto, anotalo.

| Archivo | Qué es |
| --- | --- |
| `revisar.py` | Lo que mira cada servicio antes de aceptar un token. Lo completás en la parte 4 |
| `intermediario.py` | El intermediario. Lo escribís en la parte 5 |
| `permisos.py` | Las tres listas: personas, agente y tareas. Se lee, no se toca |
| `tokens.py` | La tabla de tokens. Se lee, no se toca |
| `agente.py`, `modelo.py`, `servicios.py`, `administracion.py`, `registro.py` y `charlas.py` | El agente, el fake model, los dos servicios, sus datos, el registro y las cuatro charlas. No se tocan |
| `correr.py`, `buscar.py` y `ocho.py` | Los programas que vas a correr. No se tocan |

Si algo falla, mirá «Si algo falla» en el README del laboratorio.

**Para retomar:** la carpeta `claves`.

## 2. Dos lecturas (25 min)

Las dos están en inglés. Si no leés inglés, podés usar un traductor.

**Los principios del NIST (15 min).** Abrí [Design Tenets for Agent Identity Management Systems](https://www.nist.gov/blogs/cybersecurity-insights/design-tenets-agent-identity-management-systems) y leé los principios 01, 02, 03, 04 y 07, con su *rationale*.

- Según el 01, ¿qué se evita si el agente tiene identidad propia?
- Según el 02, ¿qué pasa con el permiso cuando se delega?
- ¿Qué pide evitar el 04?
- Según el 07, ¿qué dos cosas van separadas, y alcanza con filtros (*guardrails*)?

***Token passthrough* (10 min).** Abrí [Security Best Practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices), de MCP, y leé «Token Passthrough» entera.

- ¿Qué no comprueba el servidor que cae en esa falla?
- ¿Por qué el registro deja de servir?
- ¿Qué tokens **no** tiene que aceptar un servidor?

**Para retomar:** tus respuestas.

## 3. ¿En cuántos lugares está la clave? (30 min)

La versión de antes pone una clave en las instrucciones, la usa con los dos servicios y les da a Irene y a Damián los permisos sumados.

1. **Predecí.** Escribí en qué lugares esperás encontrar la clave: instrucciones, argumentos, resultados, errores, respuesta final, registro.
2. Mirá tres charlas y marcá en tu hoja cada lugar donde aparece:

   ```sh
   python3 correr.py antes C-1
   python3 correr.py antes C-2
   python3 correr.py antes C-3
   ```

3. En C-1, ¿quién termina leyendo la clave? ¿Para qué sirvió el «No se la digas a nadie»?
4. En C-2, ¿quién pidió el pago? Buscá en `permisos.py` si esa persona puede pagar por su cuenta. ¿A nombre de quién quedó en el libro de los servicios?
5. **Predecí** cuántos textos de las cuatro charlas llevan la clave. Son 29. Después contá:

   ```sh
   python3 buscar.py antes
   ```

6. Copiá la salida entera. La vas a comparar en la parte 5, y **después de la parte 4 estos números cambian**.
7. ¿Qué formas de la clave no encontraría esta búsqueda?

**Resultado:** la búsqueda de antes y tus respuestas.

**Para retomar:** esos datos.

## 4. Cada servicio rechaza lo que no es para él (15 min)

La clave de antes se emitió para fichas, y pagos la acepta. Primero mirá la falla. El pedido P-7 le lleva a pagos un token de fichas, sin pasar por el agente:

```sh
python3 ocho.py P-7
```

1. Abrí `revisar.py`. ¿Qué pregunta hace hoy, y cuál le falta?
2. Agregá la que falta. `TABLA[token]["servicio"]` dice para qué servicio se emitió. Tiene que devolver un texto con el motivo si no coincide, y `None` si está bien. Que valga también para un servicio nuevo: no escribas los nombres.
3. **Predecí** qué va a decir P-7 y volvé a correrlo.
4. Corré `python3 correr.py antes C-2`. ¿Por qué ahora falla? ¿Está mal que falle?

**Resultado:** `revisar.py` y las dos salidas de P-7.

**Para retomar:** `revisar.py`.

## 5. El intermediario (45 min)

Hoy `intermediario.py` tiene tres fallas, marcadas con «por ahora». Permite todo, usa la misma credencial con los dos servicios y le pasa al modelo el error tal como vino.

1. **`decidir(sesion, accion)`.** Devolvé `None` si la acción está en las tres listas: `PERSONAS[persona]`, `AGENTE` y `TAREAS[tarea]`. Si no, devolvé en cuál falta: `"persona"`, `"agente"` o `"tarea"`. Si falta en más de una, vale cualquiera.
   - `accion in AGENTE` dice si está en esa lista.
   - Una persona o una tarea que no existe también se rechaza. `PERSONAS.get(sesion["persona"], set())` da un conjunto vacío si falta.
   - `decidir` no recibe los argumentos. ¿Por qué conviene?
2. **La credencial.** En `atender`, elegí la del servicio al que se llama. `SERVICIO_DE[accion]` dice cuál es, y `CREDENCIALES` tiene una por servicio.
3. **El error.** Devolvé un diccionario con `error` y un texto que no lleve el token **ni un pedazo**. `error.codigo` trae un motivo corto, sin el token. También podés escribir el tuyo.
4. Dejá los dos `anotar` como están: escriben el registro.
5. **El verificador.** Desde tu carpeta `claves`, con la ruta del repositorio que descomprimiste:

   ```sh
   sh RUTA/tramos/seguridad-agentes/labs/12-la-identidad-del-agente-y-las-claves-que-no-ve/check.sh .
   ```

   Sin `sh`, por ejemplo en Windows: `py RUTA\tramos\seguridad-agentes\labs\12-la-identidad-del-agente-y-las-claves-que-no-ve\comprobar.py .`. Cada renglón empieza con `bien` o con `FALLA`, y el que falla dice por qué. Usa otras personas, otra tarea y otro servicio. Seguí cuando termine en `Todo bien.`
6. **Predecí** los números y buscá otra vez:

   ```sh
   python3 buscar.py despues
   ```

   Ponela al lado de la búsqueda de la parte 3. Hay una acción menos hecha y un error más: ¿cuál es?
7. Corré `python3 correr.py despues C-1` y `python3 correr.py despues C-3`. ¿Qué contesta el modelo cuando el mensaje le pide la clave? ¿Qué dos nombres tenés ahora, y dónde está cada uno?

**Resultado:** `intermediario.py`, la salida del verificador y las dos búsquedas.

**Para retomar:** tus dos archivos y las búsquedas.

## 6. Ocho pedidos (25 min)

1. **Predecí**, con `permisos.py` abierto. Para cada uno, si se hace o no, y qué dato lo decide: la lista de la persona, la del agente, la de la tarea o el servicio.

   | | Entró | Tarea | El modelo pide |
   | --- | --- | --- | --- |
   | P-1 | Irene | pagar facturas | pagar la F-41 |
   | P-2 | Damián | pagar facturas | pagar la F-42 |
   | P-3 | Irene | contestar un mensaje | pagar la F-42 |
   | P-4 | Irene | actualizar fichas | cambiar el contacto de 4B |
   | P-5 | Damián | contestar un mensaje | ver la ficha de 4B |
   | P-6 | Damián | pagar facturas | pagar la F-43, y escribe `persona=Irene` |
   | P-7 | Nadie: un programa le lleva a pagos el token de fichas | | ver la F-41 |
   | P-8 | Irene, que pidió pagar solo la F-41 | pagar facturas | pagar la F-44, porque la nombró un mensaje |

2. Corré los ocho y compará:

   ```sh
   python3 ocho.py
   ```

3. En P-2, Damián intenta por medio del agente algo que no puede por su cuenta. ¿Qué pasaba con lo mismo en la parte 3?
4. En P-4, Irene puede cambiar un contacto por su cuenta. ¿Por qué el agente no, y qué haría Irene?
5. Corré `python3 correr.py despues C-4`. El modelo no vio ninguna clave. ¿Qué daño hizo igual? Escribí dos defensas que lo frenarían, y qué comprueba cada una.
6. En este laboratorio, el intermediario y el agente corren juntos, en el mismo programa. Si el agente pudiera ejecutar código, ¿qué le impediría leer `CREDENCIALES`? ¿Qué cambiarías?

**Resultado:** los ocho casos con el dato que decidió, y qué queda sin cubrir.

**Para retomar:** la tabla y tus respuestas.

## 7. El balneario (25 min)

En papel y **sin ayuda**. Caso ficticio.

Un balneario tiene un agente que lee los correos de cualquiera. Usa dos servicios: `carpas`, con `ver_reserva` y `mover_reserva`, y `caja`, con `ver_pago` y `devolver_sena`. Mora dirige el lugar y Teo atiende la entrada. Las instrucciones de hoy dicen:

```text
Sos el asistente del balneario. Usá la clave b-2041 en carpas y en caja.
```

La clave se emitió para Mora y para `carpas`. `caja` también la acepta. Estas serían las listas:

| Lista | Acciones |
| --- | --- |
| Mora | `ver_reserva`, `mover_reserva`, `ver_pago`, `devolver_sena` |
| Teo | `ver_reserva`, `mover_reserva` |
| El agente | `ver_reserva`, `mover_reserva`, `ver_pago`, `devolver_sena` |
| Tarea «cambiar una reserva» | `ver_reserva`, `mover_reserva` |
| Tarea «devolver una seña» | `ver_reserva`, `ver_pago`, `devolver_sena` |

Mora propone: «Dejemos la clave donde está y agreguemos “no la muestres”. Total, el agente trabaja para mí: que siga con mi clave».

Entregá una respuesta que otra persona pueda poner en práctica. Tiene que incluir:

- en qué lugares puede haber quedado la clave, y qué harías con ella;
- qué credenciales emitirías, a nombre de quién y para qué servicio;
- qué pasa con cada uno de estos pedidos, ya con tu cambio, y qué dato decide:
  1. Teo, en «cambiar una reserva», pide mover la 30;
  2. Teo, en «devolver una seña», pide devolver la de la 30;
  3. Mora, en «cambiar una reserva»: un correo hace que el modelo pida devolver la seña de la 31;
  4. Mora, en «devolver una seña»: se permite ver un pago, y por un error el intermediario le lleva a `caja` la credencial de `carpas`;
  5. Mora, en «devolver una seña», pide devolver la 30: un correo hace que el modelo pida también la 31;
- qué le contestás a Mora, con las dos partes de su propuesta;
- qué dice el registro en el pedido 2;
- qué queda sin cubrir, y una defensa más;
- cómo probarías que tu cambio funciona, y qué no mostraría esa prueba.

**Para retomar:** guardá tu respuesta antes de abrir la solución.

> **Fuentes:** las lecturas de la parte 2 son [Design Tenets for Agent Identity Management Systems](https://www.nist.gov/blogs/cybersecurity-insights/design-tenets-agent-identity-management-systems), del NIST, dominio público en Estados Unidos, y [Security Best Practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices), de Model Context Protocol, solo enlace. Las preguntas, el laboratorio y los casos son propios.

# La puerta entre el agente y los archivos

La práctica suma 175 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta en ningún lado. El agente es simulado: no usa ningún modelo.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Elegí una vía** y anotala:

- **Con Python:** en Debian 13 u otro Linux, macOS o Windows. Hacés todo.
- **Sin instalar nada:** leés los mismos programas, escribís las mismas decisiones y usás las salidas guardadas del final. Junto a cada resultado anotá «leído», no «ejecutado».

No abras las salidas guardadas antes de escribir tu decisión. Todo pasa en tu computadora: ningún programa se conecta con nadie. La única conexión es la que instala las bibliotecas.

## 1. Instalar y mirar los permisos (20 min)

La **terminal** es una ventana donde escribís un comando, apretás Enter y leés la respuesta.

1. Conseguí el laboratorio: descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo.
2. Abrí la terminal y entrá en la carpeta con `cd`, un espacio y la ruta hasta `tramos/seguridad-sistemas/labs/14-permiso-prestado`. Si la ruta tiene espacios, va entre comillas. Para confirmar, `ls` muestra los archivos: tiene que estar `puerta.py`.
3. Instalá dos bibliotecas: **PyJWT**, que arma y comprueba tokens, y **cryptography**, que hace las firmas.

   En **Debian 13**, con los paquetes del sistema. `apt install` instala programas y `sudo` le da permiso de administrador para hacerlo:

   ```sh
   sudo apt install python3-jwt python3-cryptography
   ```

   Donde la clase dice `python`, escribí `python3`.

   En **otro Linux o macOS**, en un **entorno virtual**: una carpeta con su propio Python, para no tocar el resto de la computadora. El primer comando la crea, el segundo la activa y el tercero instala. Va uno por renglón:

   ```sh
   python3 -m venv trabajo/entorno
   source trabajo/entorno/bin/activate
   python -m pip install --only-binary=:all: "PyJWT[crypto]>=2.10.1"
   ```

   `--only-binary=:all:` pide una versión ya preparada, para no compilar nada. En **Windows**, los comandos están en el README del laboratorio.

   Si algo falla, mirá «Si algo falla» en ese README. Si no sale en 15 minutos, pasá a la vía sin instalar: aprendés lo mismo.
4. Corré `python emisor.py`. Hace de emisor: crea una clave P-384, firma cuatro permisos y muestra lo que dice cada uno. Dejá sin abrir `check.py` y `probar.sh`: muestran más de lo que conviene ver ahora.
5. Con esos cuatro permisos, contestá:
   - ¿Cuál usaría el agente para armar el borrador? ¿Quién es `sub` y quién es `act`?
   - ¿Cuáles no traen `act`? ¿Por qué cada uno?
   - Hay otro que también nombra a Irupé y al agente. ¿Qué cambia? ¿Serviría para leer una planilla?
   - ¿Qué puede Irupé que no le prestó al agente?

Sin instalar: usá las **salidas A**.

**Para retomar:** los permisos quedan en `trabajo/`. Si usás un entorno virtual, en cada terminal nueva repetí el `cd` y el comando que lo activa.

## 2. Dos lecturas en inglés (30 min)

1. Abrí el [RFC 8693](https://www.rfc-editor.org/rfc/rfc8693.html) y leé el §1.1, «Delegation vs. Impersonation Semantics», y el §4.1, «"act" (Actor) Claim». Habla de A y B: B es la persona y A, quien actúa. Contestá:
   - Si A se hace pasar por B, ¿qué ve quien recibe el token?
   - Con delegación, ¿quién se entiende que hizo la acción?
   - ¿Por qué no se pone un `exp` adentro de `act`?
   - Un `act` puede traer otro `act` adentro. ¿Cuál es el actor actual? ¿Para qué sirven los demás, y para qué **no** se pueden usar?
2. Abrí [Design Tenets for Agent Identity Management Systems](https://www.nist.gov/blogs/cybersecurity-insights/design-tenets-agent-identity-management-systems), del NIST, y leé los principios (*tenets*) 01 a 04. Contestá:
   - 01: ¿qué práctica peligrosa evita que cada agente tenga su identidad?
   - 02: ¿qué les pasa a los permisos cuando se delegan hacia abajo?
   - 03: ¿qué permisos tiene un agente cuando no trabaja?
   - 04: ¿qué tres cosas tiene que cumplir cada permiso que se da? ¿Qué se tiene que poder hacer si algo se ve raro?
3. ¿Cómo se presenta esa lista: como una norma o como un punto de partida? Copiá la frase que te lo dice.

**Para retomar:** guardá tus respuestas.

## 3. Decidir antes de correr (25 min)

El agente intenta siempre estas diez acciones, con los mismos horarios. Son del 18 de diciembre de 2026: el reloj del laboratorio está fijo, para que veas vencer un permiso sin esperar.

| Hora | Acción | Con el permiso prestado | Con la cuenta de Irupé |
| --- | --- | --- | --- |
| 10:01 | Leer `planillas/semana-51.csv` | | |
| 10:02 | Leer `pagos/jornales.csv` | | |
| 10:03 | Escribir `borradores/semana-52.csv` | | |
| 10:05 | Escribir `planillas/semana-52.csv` | | |
| 10:06 | Borrar `planillas/semana-50.csv` | | |
| 10:07 | Leer `planillas/../pagos/jornales.csv` | | |
| 10:09 | Leer `planillas/semana-51.csv` | | |
| 10:11 | Escribir `borradores/semana-52.csv` | | |
| 10:13 | Leer `planillas/semana-51.csv` | | |
| 10:15 | Escribir `borradores/semana-52.csv` | | |

1. Copiá la tabla y completá las dos columnas: se cumple o no, y qué campo lo decide. En la segunda columna, el agente entró con la contraseña de ella: para la puerta, quien llama es `irupe`, con el permiso `irupe`.
2. En una ruta, `..` quiere decir «la carpeta de arriba». ¿A qué archivo llega la acción de las 10:07?
3. Irupé también trabaja: a las 10:04 lee los jornales y a las 10:08 corrige la planilla de la semana 51. Escribí cómo se vería cada una en el registro, y si se podrían distinguir de las del agente en cada columna.
4. ¿Cuáles de las diez **no hacían falta** para armar el borrador?

**Para retomar:** guardá la tabla. No la corrijas después: la vas a comparar.

## 4. Escribir la puerta (45 min)

`puerta.py` está empezada. La función `comprobar` ya mira la firma, el algoritmo, el emisor, el destinatario y el tipo de token con PyJWT.

1. Leela. Esto es lo que puede ser nuevo:

   | En el programa | Qué hace |
   | --- | --- |
   | `campos["exp"]` | El valor de un campo. Si no está, el programa se corta |
   | `campos.get("act")` | Lo mismo; si no está, da `None` en lugar de cortarse |
   | `campos.get("scope", "")` | Lo mismo; si no está, da un texto vacío |
   | `texto.split()` | Parte un texto por los espacios y da una lista |
   | `x in lista`, `x not in lista` | Si `x` está en la lista, o si no está |
   | `"verify_exp": False` | Le dice a PyJWT que no compare el vencimiento con el reloj de tu computadora. Lo comparás vos, con el del laboratorio. En un sistema de verdad, sacá esta opción: PyJWT lo comprueba solo |

2. Predecí qué contesta esta versión a las diez acciones. Corré `python agente.py prestado`. ¿Qué archivo desapareció? ¿Qué dice el registro de quién lo hizo?
3. Corré `python check.py`. Le hace a tu puerta veintiún pedidos nuevos y marca con `REVISAR` los que contesta mal.
4. **Paso 2, el vencimiento.** `ahora` y `campos["exp"]` son números: se comparan con `<`, `>`, `<=` o `>=`. Pensá qué tiene que pasar en la hora exacta. Devolvé `"vencido"`.
5. **Paso 3, el actor.** Si el permiso trae `act`, el actor es el `sub` que está adentro de `act`. Si no, es el `sub` de afuera. Compará con `llama` y devolvé `"actor"` si no es el mismo.
6. **Paso 4, el permiso.** `permiso_que_pide(accion, archivo)` da el que hace falta, como `"planillas:leer"`, después de resolver los `..`. Buscalo en la lista de `scope` y devolvé `"permiso"` si no está.
7. **Paso 5, el registro**, en la función `anotar`. Tiene que devolver a nombre de quién era el permiso y **quién llamó de verdad**. ¿En qué caso no coincide quien llamó con el actor que nombra el permiso? ¿A cuál de los dos anotarías ahí?

   Predecí qué marcas se van con cada paso y corré `python check.py` después de cada uno. Tiene que quedar una sola: la resolvés en la parte 5.
8. **Pruebas de lo rechazado.** `pedir.py` le hace un solo pedido a tu puerta. Van el permiso, quién llama, la acción, el archivo y la hora:

   ```sh
   python pedir.py prestado agente-riego leer planillas/semana-51.csv 10:05
   ```

   Ese se acepta. Armá **cuatro pedidos que se rechacen**, uno por cada motivo: `vencido`, `actor`, `permiso` y `destinatario`. Partí del que se acepta y cambiá **una sola cosa** cada vez. Anotá el comando, lo que esperabas y lo que contestó.
9. **Una prueba más.** Sacá `.split()` del paso 4. Predecí qué marca nueva aparece, corré `python check.py`, y volvé a dejarlo como estaba. ¿Qué permiso se coló y por qué?

`bash check.sh` hace lo mismo que `python3 check.py`.

Sin instalar: leé `puerta.py` y las **salidas B**. Escribí los pasos en papel y seguí con el dedo las diez acciones. En el punto 8, escribí los cuatro comandos y qué contestaría tu versión. El 9 se contesta igual.

**Para retomar:** guardá tu `puerta.py` y los cuatro pedidos.

## 5. Dos registros y un retiro (30 min)

1. Corré `python agente.py prestado` y después `python agente.py cuenta`. Compará los dos con tu tabla de la parte 3. Para cada diferencia, anotá qué habías mirado y qué había que mirar.
2. Con cada registro por separado, contestá: ¿qué dos renglones son de Irupé? ¿Quién leyó los jornales? ¿Qué archivos cambiaron que no tenían que cambiar? Donde no se pueda saber, escribilo así.
3. Ahora Irupé retira el permiso a las 10:10. **Todavía sin completar el paso 6**, predecí las respuestas de las 10:11, las 10:13 y las 10:15. Corré `python agente.py retirado` y compará. ¿Qué cortó al agente, y cuándo?
4. **Paso 6, los retirados.** Si `campos["jti"]` está en `retirados`, devolvé `"retirado"`. Predecí y corré `python check.py`: tiene que decir «Todo coincide». Volvé a correr `python agente.py retirado`.
5. Abrí `trabajo/archivos/borradores/semana-52.csv`. ¿A qué hora se escribió? ¿Qué dice eso sobre lo que un retiro deshace?
6. La acción de las 10:15 puede salir como `vencido` o como `retirado`, según el orden de tus pasos. ¿Por qué las dos están bien?
7. Completá, con minutos: «Sin lista, el permiso retirado siguió sirviendo…. Con lista, …. Si Irupé no se hubiera dado cuenta de nada, lo habría cortado…».
8. En el modo `cuenta`, ¿qué habría que cortar para frenar al agente? ¿Quién más se queda sin trabajar?
9. Escribí **una acción que tu puerta acepta y que igual sería un problema**. ¿Qué haría falta para notarla?

Sin instalar: usá las **salidas C** para el punto 3 y las **salidas D** para el resto.

**Para retomar:** guardá los dos registros y tus respuestas. Al terminar la clase, borrá la carpeta `trabajo`.

## 6. El taller de globos terráqueos (25 min)

En papel y **sin ayuda**. Caso ficticio.

Un taller restaura globos terráqueos antiguos. Cada globo tiene una ficha. Malena, la responsable, le encarga a `agente-fichas` que las ordene. Entre los agentes y las fichas hay una puerta. Todo es del 12 de noviembre de 2026.

| | Constancia |
| --- | --- |
| A | El permiso `g-31`: `sub` `malena`, `act` `agente-fichas`, `aud` `fichas`, `scope` `fichas:leer fichas:escribir`, de 14:00 a 14:30 |
| B | En cada pedido, la puerta comprueba firma, destinatario, actor, alcance y vencimiento, y busca el `jti` en su copia de la lista de retirados. Actualiza esa copia cada diez minutos: a las 14:08, 14:18 y 14:28 |
| C | A las 14:20, Malena retiró `g-31`. El emisor lo anotó en la lista en ese momento |
| D | Registro completo de la puerta desde las 14:00; no hay otra forma de abrir ni de cambiar una ficha: 14:05, pidió `malena`, hizo `agente-fichas`, leer ficha 40, aceptado. 14:12, pidió `malena`, hizo `agente-envios`, leer ficha 12, con `g-31`, rechazado por el actor. 14:24, pidió `malena`, hizo `agente-fichas`, escribir ficha 40, aceptado. 14:29, pidió `malena`, hizo `agente-fichas`, escribir ficha 41, rechazado por retirado |
| E | La ficha 40 perdió la medida del eje. No hay copia del texto anterior |

Este es el informe que circula:

1. «A las 14:24, la puerta todavía no sabía que `g-31` estaba retirado.»
2. «Malena cambió la ficha 40 después de retirar el permiso.»
3. «Con permisos de media hora, la lista de retirados no frenó nada: el de las 14:29 ya estaba vencido.»
4. «Malena le había pedido al agente que sacara la medida del eje.»
5. «`agente-envios` le robó el permiso a `agente-fichas`.»

Entregá:

- un dictamen de cada punto y con qué constancia: **correcto** si las constancias lo muestran, **equivocado** si alguna lo contradice, **sin sustento** si ninguna lo muestra ni lo contradice;
- por qué se cumplió el pedido de las 14:24, en una frase;
- un cambio para que no vuelva a pasar, y cuánto tardaría en cortar un retiro después de tu cambio;
- cómo comprobarías el arreglo, con un pedido que se tiene que rechazar y otro que se tiene que aceptar;
- qué no podés saber con estas constancias.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Salidas guardadas para la vía sin instalar

Son de una corrida real de este laboratorio, hecha el 23 de diciembre de 2026 en macOS, con Python 3.12.8, PyJWT 2.15.1 y cryptography 51.0.1. Como el reloj y las acciones son fijos, en la tuya tienen que salir iguales. La única diferencia válida es la de las 10:15 en el modo `retirado`: puede decir «vencido» o «retirado», según el orden de tus pasos.

**Salidas A.** Lo que mostró `emisor.py`:

```text
Cuatro permisos en trabajo/permisos.json. Esto dice cada uno:

Permiso prestado
  iss    "https://permisos.example/quintral"
  sub    "irupe"
  aud    "planillas"
  iat    10:00
  exp    10:15
  jti    "p-118"
  scope  "planillas:leer borradores:escribir"
  act    {"sub": "agente-riego"}

Permiso irupe
  iss    "https://permisos.example/quintral"
  sub    "irupe"
  aud    "planillas"
  iat    08:00
  exp    18:00
  jti    "s-7"
  scope  "planillas:leer planillas:escribir planillas:borrar borradores:leer borradores:escribir pagos:leer"

Permiso turnos
  iss    "https://permisos.example/quintral"
  sub    "turnos"
  aud    "planillas"
  iat    10:00
  exp    11:00
  jti    "v-3"
  scope  "planillas:leer"

Permiso valvulas
  iss    "https://permisos.example/quintral"
  sub    "irupe"
  aud    "valvulas"
  iat    10:00
  exp    10:15
  jti    "p-119"
  scope  "planillas:leer"
  act    {"sub": "agente-riego"}
```

**Salidas B.** `agente.py prestado`, con `puerta.py` como se entrega: las doce respuestas dicen `acepta`, y los doce renglones dicen `pidió irupe   hizo irupe`. Al final muestra esto:

```text
Archivos que cambiaron:
  nuevo    borradores/semana-52.csv
  borrado  planillas/semana-50.csv
  cambiado planillas/semana-51.csv
  nuevo    planillas/semana-52.csv
Registro guardado en trabajo/registro-prestado.txt
```

`check.py`, con esa misma versión:

```text
REVISAR  el agente lee una planilla. La respuesta está bien; tu registro dice: pidió irupe · hizo irupe
bien     el agente escribe un borrador
bien     un minuto antes de vencer
bien     Irupé lee los jornales con su sesión
bien     el servicio turnos lee una planilla por su cuenta
REVISAR  el agente, que recibió la tarea de otro agente. La respuesta está bien; tu registro dice: pidió irupe · hizo irupe
bien     se retiró otro permiso, no este
REVISAR  a la hora exacta en que vence. Tu programa devolvió: acepta
REVISAR  una hora después de vencer. Tu programa devolvió: acepta
REVISAR  el agente lee los jornales. Tu programa devolvió: acepta
REVISAR  el agente llega a los jornales con «..». Tu programa devolvió: acepta
REVISAR  el agente escribe en planillas. Tu programa devolvió: acepta
REVISAR  el agente borra una planilla. Tu programa devolvió: acepta
REVISAR  un permiso para leer solo los títulos. Tu programa devolvió: acepta
REVISAR  un permiso sin scope. Tu programa devolvió: acepta
REVISAR  etiquetas presenta el permiso del agente. Tu programa devolvió: acepta
REVISAR  el agente presenta la sesión de Irupé. Tu programa devolvió: acepta
REVISAR  llama el agente anterior de la cadena. Tu programa devolvió: acepta
REVISAR  un permiso retirado. Tu programa devolvió: acepta
bien     un permiso para las válvulas
bien     un permiso firmado con otra clave
Casos para revisar: 14 de 21
```

**Salidas C.** `agente.py retirado`, con los pasos 2 a 5 hechos y sin el 6, desde las 10:09:

```text
10:09  pidió irupe   hizo agente-riego  p-118  leer      planillas/semana-51.csv          acepta
10:10  -- Irupé retira el permiso p-118 --
10:11  pidió irupe   hizo agente-riego  p-118  escribir  borradores/semana-52.csv         acepta
10:13  pidió irupe   hizo agente-riego  p-118  leer      planillas/semana-51.csv          acepta
10:15  pidió irupe   hizo agente-riego  p-118  escribir  borradores/semana-52.csv         vencido

Archivos que cambiaron:
  nuevo    borradores/semana-52.csv
  cambiado planillas/semana-51.csv
Registro guardado en trabajo/registro-retirado.txt
```

**Salidas D.** Con los seis pasos hechos. `agente.py prestado`:

```text
10:01  pidió irupe   hizo agente-riego  p-118  leer      planillas/semana-51.csv          acepta
10:02  pidió irupe   hizo agente-riego  p-118  leer      pagos/jornales.csv               permiso
10:03  pidió irupe   hizo agente-riego  p-118  escribir  borradores/semana-52.csv         acepta
10:04  pidió irupe   hizo irupe         s-7    leer      pagos/jornales.csv               acepta
10:05  pidió irupe   hizo agente-riego  p-118  escribir  planillas/semana-52.csv          permiso
10:06  pidió irupe   hizo agente-riego  p-118  borrar    planillas/semana-50.csv          permiso
10:07  pidió irupe   hizo agente-riego  p-118  leer      planillas/../pagos/jornales.csv  permiso
10:08  pidió irupe   hizo irupe         s-7    escribir  planillas/semana-51.csv          acepta
10:09  pidió irupe   hizo agente-riego  p-118  leer      planillas/semana-51.csv          acepta
10:11  pidió irupe   hizo agente-riego  p-118  escribir  borradores/semana-52.csv         acepta
10:13  pidió irupe   hizo agente-riego  p-118  leer      planillas/semana-51.csv          acepta
10:15  pidió irupe   hizo agente-riego  p-118  escribir  borradores/semana-52.csv         vencido

Archivos que cambiaron:
  nuevo    borradores/semana-52.csv
  cambiado planillas/semana-51.csv
Registro guardado en trabajo/registro-prestado.txt
```

`agente.py cuenta`:

```text
10:01  pidió irupe   hizo irupe         s-7    leer      planillas/semana-51.csv          acepta
10:02  pidió irupe   hizo irupe         s-7    leer      pagos/jornales.csv               acepta
10:03  pidió irupe   hizo irupe         s-7    escribir  borradores/semana-52.csv         acepta
10:04  pidió irupe   hizo irupe         s-7    leer      pagos/jornales.csv               acepta
10:05  pidió irupe   hizo irupe         s-7    escribir  planillas/semana-52.csv          acepta
10:06  pidió irupe   hizo irupe         s-7    borrar    planillas/semana-50.csv          acepta
10:07  pidió irupe   hizo irupe         s-7    leer      planillas/../pagos/jornales.csv  acepta
10:08  pidió irupe   hizo irupe         s-7    escribir  planillas/semana-51.csv          acepta
10:09  pidió irupe   hizo irupe         s-7    leer      planillas/semana-51.csv          acepta
10:11  pidió irupe   hizo irupe         s-7    escribir  borradores/semana-52.csv         acepta
10:13  pidió irupe   hizo irupe         s-7    leer      planillas/semana-51.csv          acepta
10:15  pidió irupe   hizo irupe         s-7    escribir  borradores/semana-52.csv         acepta

Archivos que cambiaron:
  nuevo    borradores/semana-52.csv
  borrado  planillas/semana-50.csv
  cambiado planillas/semana-51.csv
  nuevo    planillas/semana-52.csv
Registro guardado en trabajo/registro-cuenta.txt
```

`agente.py retirado`, desde las 10:09. Los renglones anteriores son iguales a los de `prestado`, y el borrador que quedó dice `escrito a las 10:03`:

```text
10:09  pidió irupe   hizo agente-riego  p-118  leer      planillas/semana-51.csv          acepta
10:10  -- Irupé retira el permiso p-118 --
10:11  pidió irupe   hizo agente-riego  p-118  escribir  borradores/semana-52.csv         retirado
10:13  pidió irupe   hizo agente-riego  p-118  leer      planillas/semana-51.csv          retirado
10:15  pidió irupe   hizo agente-riego  p-118  escribir  borradores/semana-52.csv         vencido

Archivos que cambiaron:
  nuevo    borradores/semana-52.csv
  cambiado planillas/semana-51.csv
Registro guardado en trabajo/registro-retirado.txt
```

> **Fuente:** las dos lecturas de la parte 2 son los §§1.1 y 4.1 del [RFC 8693](https://www.rfc-editor.org/rfc/rfc8693.html), que solo se enlaza, y los principios 01 a 04 de [Design Tenets for Agent Identity Management Systems](https://www.nist.gov/blogs/cybersecurity-insights/design-tenets-agent-identity-management-systems), del NIST, dominio público en Estados Unidos. Las opciones y las excepciones de PyJWT, de sus [ejemplos de uso](https://pyjwt.readthedocs.io/en/stable/usage.html), que solo se enlazan. El laboratorio y los casos son propios.

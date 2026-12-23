# Un registro que se puede creer

**Ayuda permitida: documentación** en las partes 1 a 4: los textos de la clase, las dos fuentes de la parte 1 y la documentación de PostgreSQL. Sirve para buscar cómo se escribe algo, no para que te den la predicción hecha. En la parte 5, **sin ayuda**. Todo es gratis y sin cuenta.

Son 130 minutos en cinco partes. Podés cortar al terminar cualquiera y seguir otro día con lo que guardaste en «Para retomar».

**Antes de correr** cada cosa, escribí qué esperás ver. **Después** compará y explicá la diferencia.

## 1. Dos fuentes, en inglés (20 min)

Abrí el [ejemplo 41.4](https://www.postgresql.org/docs/17/plpgsql-trigger.html), «A PL/pgSQL Trigger Function for Auditing», en la documentación de PostgreSQL. Leé desde el título del ejemplo hasta el `CREATE TRIGGER`. Después abrí [Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html), de OWASP, y leé «Event attributes» y «Data to exclude».

1. Completá con las columnas de `emp_audit`: cuál dice cuándo, cuál dice quién y cuáles dicen qué. ¿Hay alguna que diga dónde?
2. Un sueldo pasa de 5000 a 6000 y es el primer cambio que se anota. ¿Qué número queda en `emp_audit`? ¿Se puede saber el otro mirando solo el registro?
3. ¿Y si antes de ese cambio la tabla tenía otra anotación de la misma persona? ¿Qué estarías suponiendo al usarla?
4. La función del ejemplo copia todas las columnas con `NEW.*`. Si mañana a la tabla le agregan el número de documento, ¿qué puede pasar? Compará con «Data to exclude».

Si una página no abre, contestá con las lecturas de la clase y anotá qué te quedó sin mirar.

**Para retomar:** guardá las cuatro respuestas.

## 2. Leer el registro y crearlo (30 min)

**Dónde.** En tu máquina virtual con Debian 13, con tu usuario común. Si no tenés la máquina, leé igual esta parte: abajo dice qué hacer.

```sh
sudo apt install postgresql git python3
git clone https://github.com/pathsto/ciberseguridad.git
cd ciberseguridad/tramos/datos/labs/15-registros-de-auditoria
bash preparar.sh
```

`preparar.sh` crea dentro de `trabajo/` una base propia, que corre con tu usuario, no abre ningún puerto y no toca la que instaló Debian. Trae la tabla `arboles` de las lecturas y tres roles: `duena`, `app` y `agente`.

Para entrar con un rol, `bash base.sh entrar app`. Para salir, `\q`. Con `< archivo` al final, corre las órdenes de ese archivo y muestra cada una arriba de su resultado.

**Ojo:** esta base deja entrar con cualquier rol sin contraseña. Alcanza para practicar porque solo tu usuario llega a ella. En una base de verdad, sin una forma de comprobar quién entra, la columna `rol` no diría nada.

**Si algo falla, no sigas con el paso siguiente:**

- `No encontré PostgreSQL`: falta el paquete. Si `apt` da error, corré `sudo apt update` y probá de nuevo.
- `La base está apagada`: pasa cuando reiniciás la máquina. `bash base.sh encender`.
- `No se pudo crear la base`: leé el mensaje de arriba. Si la carpeta está compartida con tu computadora, cloná el repositorio en la carpeta personal de la máquina virtual.
- `relation "cambios" already exists`: ya habías creado el registro. Seguí con el punto 3.
- `current transaction is aborted`: hubo un error antes. Buscá el primero y mirá ese.
- Querés empezar de nuevo: `bash base.sh apagar`, mové `trabajo/` a otro lugar y corré `preparar.sh` otra vez.

1. Abrí `registro.sql` y leelo entero. Tiene cuatro partes numeradas. Sin correr nada, anotá: qué queda en `riego_antes` cuando se agrega un árbol y por qué; en qué línea está la decisión de no copiar el teléfono; qué pasaría sin la línea que empieza con `REVOKE`.
2. Creá el registro con `bash base.sh registro`. Entra como `duena` y corre ese archivo.
3. Abrí `pasos/1-app.sql` y `pasos/2-agente.sql`. Para cada orden escribí **cuántas anotaciones** va a dejar y con qué rol. Hay algunas que no dejan ninguna.
4. Corré los dos y mirá:

   ```sh
   bash base.sh entrar app < pasos/1-app.sql
   bash base.sh entrar agente < pasos/2-agente.sql
   bash base.sh entrar duena < pasos/3-mirar.sql
   ```

5. Compará con tu lista. Explicá, con la orden que lo produjo: por qué hay una anotación donde el riego no cambió, por qué falta un número y por qué el árbol 99 no figura.

**Sin máquina virtual:** hacé los puntos 1 y 3. Los resultados de todas las órdenes están en `guardado/sesiones.txt`: abrilo recién después de escribir tus predicciones y leé hasta la salida de `3-mirar.sql`.

**Para retomar:** guardá tu lista de predicciones y las explicaciones. Apagá la base con `bash base.sh apagar`.

## 3. Tratar de cambiar el registro (30 min)

Cada prueba se hace **entrando con el rol**, como lo haría el programa.

1. Leé los diez intentos de `pasos/4-intentos.sql`. Armá una tabla con cinco columnas: intento, qué busca quien lo hace, ¿puede `app`?, ¿puede `agente`? y qué respondió la base. Completá las tres del medio antes de correr.
2. Corrélos con cada rol.

   ```sh
   bash base.sh entrar app < pasos/4-intentos.sql
   bash base.sh entrar agente < pasos/4-intentos.sql
   ```

3. Mirá los mensajes de los intentos 5 y 6. Los dos dicen que no, por razones distintas. ¿Cuál se podría habilitar dando con `GRANT` un permiso sobre la tabla, y cuál no?
4. Ahora la dueña. Leé `pasos/5-duena.sql` y anotá qué va a mostrar cada `SELECT`. Las tres pruebas terminan en `ROLLBACK`, así que no queda nada cambiado. Corrélo con `bash base.sh entrar duena < pasos/5-duena.sql` y escribí en una frase qué demuestra cada una.
5. Alguien prefiere no entrar con cada rol: entra como superusuario y usa `SET ROLE app`, que hace valer los permisos de `app`. Leé `pasos/6-set-role.sql`, predecí qué rol queda anotado y corrélo con `bash base.sh entrar postgres < pasos/6-set-role.sql`. ¿Para qué sirve esa forma de probar y qué deja sin probar?
6. Escribí qué esperás que diga `bash check.sh` y corrélo. Repite estas pruebas y otras. Las respuestas de la parte 4 todavía no están: es normal que lo diga.

**Sin máquina virtual:** hacé las predicciones y comparalas con `guardado/sesiones.txt`, una salida por vez.

**Para retomar:** guardá la tabla de intentos y la salida de `check.sh`.

## 4. Reconstruir y comparar (30 min)

Pasó un rato en la guardería: hubo muchos cambios y un reclamo. Alguien dice que su árbol no se regaba así cuando lo dejó.

```sh
bash base.sh ronda
```

Eso arma otra base, `ronda`, con ocho árboles y cambios al azar, distintos cada vez. Te dice por qué árbol es el reclamo. También deja en `trabajo/ronda/` las tablas en archivos `.csv` y `copia.csv`, una copia de `arboles` hecha **antes** de todos los cambios. **No abras la copia todavía**, ni leas cómo está hecha la ronda en `base.sh`.

Entrá con `bash base.sh entrar duena ronda`. Estas dos consultas alcanzan; cambiá el número por el del árbol que mires:

```sql
SELECT id, nombre, riego FROM arboles ORDER BY id;
SELECT id, rol, operacion, riego_antes, riego_despues, telefono_cambio
FROM cambios WHERE arbol = 3 ORDER BY id;
```

**Sin máquina virtual:** usá la ronda de `guardado/ronda/`. Son los mismos archivos; `reclamo.txt` dice el árbol. Se abren con un editor de texto o una planilla de cálculo.

1. Reconstruí en papel el riego del árbol del reclamo, desde hoy hacia atrás, como en la primera lectura. Anotá en cada paso si encaja.
2. ¿Qué anotación cambió el riego al valor de hoy, y con qué rol? Decí en qué columnas lo viste.
3. Hacé el mismo control con los demás árboles. Hay uno, y solo uno, donde un «antes» no es el «después» de la anotación anterior de ese árbol. ¿Cuál es el árbol, y qué número tiene la anotación con ese «antes»?
4. Hay un árbol que ya no está. Reconstruí su fila con lo que diga el registro. ¿Qué dato no podés recuperar?
5. Completá `respuestas.txt`, en la carpeta de la ronda. **Recién ahora** abrí `copia.csv` y compará: el riego del reclamo y la fila del árbol que falta. ¿Coinciden? ¿Qué agrega la copia que el registro no tenía?
6. Comprobá con `bash check.sh`. Sin máquina virtual, desde la carpeta del laboratorio, `python3 revisar.py guardado/ronda` (en Windows puede ser `py`).
7. Escribí para Haydée, en cinco líneas: qué decía el árbol del reclamo cuando llegó, qué rol dejó el valor de hoy, qué pasó con el árbol que no encaja y qué **no** podés asegurar. En los números de `cambios` hay además un salto: decí qué se puede concluir de eso.

En `respuestas.txt` vas a encontrar estos campos:

| Campo | Qué va |
| --- | --- |
| `riego_en_la_copia` | el riego del reclamo antes de todos los cambios |
| `anotacion_que_dejo_el_riego_de_hoy` | número de la anotación que cambió el riego al valor de hoy |
| `rol_de_esa_anotacion` | el rol de esa anotación |
| `arbol_que_no_encaja` | el número del árbol que no encaja |
| `primera_anotacion_que_no_encaja` | número de la anotación cuyo «antes» no es el «después» de la anterior: de las dos que no coinciden, la más nueva |

**Para retomar:** guardá la reconstrucción, `respuestas.txt` y tu informe.

## 5. El tope de los kartings (20 min)

**Sin ayuda** y en papel. Caso ficticio.

Una pista de karting guarda en la tabla `karts` el tope de velocidad de cada uno. Hay tres roles: `mostrador`, que usan las personas que atienden; `cronometro`, un programa, y `taller`, el dueño de las tablas. Un trigger anota cada cambio en `historial`, con una función `SECURITY DEFINER` que guarda `session_user`. Estos son los permisos sobre `historial`:

| Rol | Permisos sobre `historial` |
| --- | --- |
| `mostrador` | `SELECT`, `INSERT` |
| `cronometro` | ninguno |
| `taller` | es el dueño |

La copia del domingo a la noche y la tabla de hoy, martes:

| kart | tope en la copia | tope hoy |
| --- | --- | --- |
| 4 | 40 | 60 |
| 7 | 45 | 45 |
| 9 | 50 | 50 |

Todo lo que hay en `historial` desde el domingo:

| id | cuando | rol | kart | tope_antes | tope_despues |
| --- | --- | --- | --- | --- | --- |
| 21 | lunes 10:02 | mostrador | 4 | 40 | 45 |
| 22 | lunes 10:40 | cronometro | 7 | 45 | 35 |
| 24 | lunes 18:15 | mostrador | 7 | 35 | 45 |
| 25 | lunes 18:20 | cronometro | 4 | 55 | 60 |
| 26 | martes 09:05 | mostrador | 9 | 50 | 50 |

Quien atiende escribió:

> 1. El kart 4 lo subió a 60 el cronómetro: está anotado, y el registro no se puede falsificar porque lo escribe un trigger.
> 2. Falta la anotación 23. Alguien del mostrador la borró.
> 3. Al kart 7 no lo tocó nadie: la copia y la tabla dicen lo mismo.
> 4. El lunes atendió Berta, así que el cambio de las 10:02 es de ella.

Entregá:

- un dictamen de cada punto: qué sostiene la evidencia, qué no y por qué;
- qué tope tenían el kart 7 y el kart 4 el lunes a las 15, y con qué seguridad lo decís;
- qué permiso sacarías primero, y si con eso alcanza para creerle al registro que ya está escrito;
- qué averiguarías fuera de la base.

`check.sh` no revisa esta parte: compará con la solución cuando la tengas escrita.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

> **Fuentes:** el registro está adaptado del ejemplo 41.4 de [Trigger Functions](https://www.postgresql.org/docs/17/plpgsql-trigger.html) y de «Writing SECURITY DEFINER Functions Safely» en [CREATE FUNCTION](https://www.postgresql.org/docs/17/sql-createfunction.html), documentación de PostgreSQL 17, © The PostgreSQL Global Development Group, [PostgreSQL License](https://www.postgresql.org/about/licence/). Cambios: otro caso, el valor anterior, `session_user` y la columna del teléfono. La parte 1 sigue además [Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: preguntas propias. Los casos, los datos y los programas son propios.

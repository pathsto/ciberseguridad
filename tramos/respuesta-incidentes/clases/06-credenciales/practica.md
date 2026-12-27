# Doce credenciales (170 min)

La práctica suma 170 minutos en seis partes. Podés cortar al terminar cualquiera: todo queda en `trabajo/`. El mejor lugar es después de la 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis, sin cuenta y, salvo la parte 1, sin internet.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia.

Necesitás Python 3.9 o posterior. **Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

## El caso

**Todo es ficticio.** En la Radio Comunitaria Totoral, Marta Quiroga dirige, Iván Sosa se ocupa de los sistemas y Lucía Ferreyra atiende al público. `asistente-programacion` es un agente de IA que avisa los cambios de la grilla por correo.

El 8 de julio de 2027, Iván encuentra que alguien entró a `edicion`, la computadora donde se editan los programas. Usaron la cuenta `estudio`, que existe solo en ese equipo. A las 13:50 UTC lo aísla: `edicion` queda encendido y sin red. Se va a reinstalar otro día.

- El servicio `publicar-grilla` y el agente corren en **otro** equipo, `servidor`. Nadie entró ahí, que se sepa.
- Ningún registro muestra que alguien haya usado las credenciales de la radio. Tampoco hay un daño en curso a la vista.
- Iván trabaja desde `notebook-ivan`, que se revisó y está bien. Está sentado al lado de `servidor`: puede usar su teclado aunque su clave no sirva.
- Cada persona tiene una contraseña distinta en cada lugar.

Estas son las doce:

| Credencial | Tipo | Quién la usa | Qué abre | Desde dónde se lee | Nota |
| --- | --- | --- | --- | --- | --- |
| `ssh-ivan` | clave de SSH | Iván | `servidor/ivan` | `edicion` `notebook-ivan` | La cuenta ivan no puede usar sudo en servidor |
| `contrasena-lucia` | contraseña | Lucía | `panel/lucia` | `edicion` | La guardó el navegador |
| `sesion-lucia` | sesión abierta | Lucía | `panel/lucia` | `edicion` | Se abre con contrasena-lucia y dura hasta que alguien la cierra |
| `clave-copias` | clave de copias | la copia nocturna | `copias` | `edicion` `archivo` | La copia corre en archivo. Ahí se guardan solo grabaciones |
| `token-servicio` | token | el servicio publicar-grilla | `pagina` | `servidor/ivan` `servidor/root` | El servicio corre en servidor |
| `token-agente` | token | el agente asistente-programacion | `correo` | `servidor/ivan` `servidor/root` | El agente corre en servidor. Sirve solo para enviar |
| `contrasena-ivan` | contraseña | Iván | `panel/ivan` | `notebook-ivan` | En un gestor de contraseñas |
| `sesion-ivan` | sesión abierta | Iván | `panel/ivan` | `notebook-ivan` | |
| `contrasena-marta` | contraseña | Marta | `panel/marta` | `sobre-cerrado` | Un papel en el escritorio de Marta |
| `ssh-marta` | clave de SSH | Marta | `servidor/marta` | `notebook-marta` | |
| `clave-socios` | contraseña de base de datos | el programa de socios | `socios` | `servidor/root` | El programa corre en servidor |
| `token-pruebas` | token | Iván | `correo-de-prueba` | `notebook-ivan` | Para probar al agente |

`servidor/ivan` es el equipo `servidor` con la cuenta `ivan`. `panel` es la página donde se carga la grilla. Si en «Desde dónde se lee» hay dos lugares, se puede leer en cualquiera de los dos.

## 1. Dos textos en inglés (25 min)

1. En [Remediating a leaked secret in your repository](https://docs.github.com/en/code-security/tutorials/remediate-leaked-secrets/remediating-a-leaked-secret), de GitHub, leé la introducción y los pasos 1 a 5. Salteá lo que es solo de las pantallas de GitHub.
2. En [Security Incident Response](https://github.com/PagerDuty/incident-response-docs/blob/master/docs/during/security_incident_response.md), de PagerDuty, leé «Compromised Data» y «Assess Risk».
3. Contestá con tus palabras y copiá la frase corta en la que te apoyás:
   - Según la introducción de GitHub, ¿qué tres cosas **no** impiden que se use un secreto filtrado?
   - En el paso 3, ¿qué se hace primero si el riesgo es alto? ¿Y si preocupa que el servicio se corte?
   - En el paso 5, ¿qué se hace después de poner el secreto nuevo?
   - Para PagerDuty, ¿importa cómo estaba guardada una clave en el equipo tocado?
   - «Assess Risk» pide cambiar todas las claves de las cuentas usadas en el ataque. ¿Qué cuenta fue en la radio, y qué cambia eso?

Si una página no abre, seguí con la otra y anotá cuál faltó.

**Para retomar:** guardá las respuestas.

## 2. Hasta dónde se llega (30 min)

1. En papel, dibujá el recorrido desde `edicion`, como el de la primera lectura. Por cada credencial: qué abre, y qué otras se leen desde ahí. Seguí hasta que no aparezca ninguna nueva.
2. Conseguí el laboratorio, si no lo tenés: [descargá el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo. Abrí la terminal y entrá en su carpeta:

   ```sh
   cd ciberseguridad-main/tramos/respuesta-incidentes/labs/06-credenciales
   python3 simular.py preparar
   ```

   `preparar` crea `trabajo/`, con cinco archivos para completar. En Windows, el comando puede ser `py` en lugar de `python3`; no lo probamos ahí.
3. Pasá tu dibujo a `trabajo/alcance.csv`, con un editor de texto. En `expuesta` va `si` o `no`. En `camino`:
   - si está expuesta, por dónde se llega, con los nombres de la tabla;
   - si no, por qué no se llega.

   Si un texto lleva una coma, va entre comillas dobles.
4. **Predecí** cuántas te va a marcar el verificador, y comprobá:

   ```sh
   python3 revisar.py alcance
   ```

   No sigas hasta que diga que están las doce: los planes parten de acá.

**Para retomar:** guardá `trabajo/` y tu dibujo.

## 3. Tres planes que fallan (35 min)

En `planes/` hay tres planes ya escritos. Los tres cambian credenciales expuestas, y los tres fallan. En el primero, `edicion` **todavía está conectado**: es la única vez en la clase.

Un plan tiene un paso por renglón, y cada paso lleva cinco minutos:

| Se escribe | Qué hace |
| --- | --- |
| `crear ssh-ivan` | Hay una nueva. La vieja sigue sirviendo. Para claves y tokens |
| `entregar ssh-ivan` | Quien la usa pasa a la nueva |
| `anular ssh-ivan` | La vieja deja de servir. Si todavía no creaste otra, nadie puede usarla |
| `cambiar contrasena-lucia` | La vieja deja de servir y Lucía ya tiene la nueva. Para contraseñas |
| `cerrar sesion-lucia` | Cierra todas las sesiones de Lucía. Ella puede volver a entrar |
| `esperar` | Deja pasar cinco minutos |

Después de cada paso actúa quien entró: usa todo lo que tiene, lee lo que encuentra y vuelve a probar.

Con cada plan, de a uno:

1. Abrí `planes/falla-1.txt` con un editor y leelo entero.
2. En `trabajo/fallas.txt`, completá `espero_1:` con qué va a quedar abierto, o qué va a parar, y por qué.
3. Corrélo:

   ```sh
   python3 simular.py correr planes/falla-1.txt
   ```

   Cada paso tiene un código, como `p01`, y su hora. Al final está la prueba de acceso: qué abre quien entró con lo que se llevó, y cómo quedó cada quien.
4. Completá `que_fallo_1:`, con el paso donde se ve, y `arreglo_1:`.

Repetí con `falla-2.txt` y `falla-3.txt`. Al terminar:

```sh
python3 revisar.py fallas
```

Contestá en papel: ¿en cuál de los tres quien entró se quedó sin nada? ¿Entonces por qué falla?

**Para retomar:** guardá `trabajo/`. **Podés cortar acá.**

## 4. Tu plan (40 min)

1. Escribí tu orden en papel. Al lado de cada credencial, poné qué tiene que haber pasado antes.
2. Pasalo a `trabajo/plan.txt`: `desde:` lleva el equipo desde el que hacés los cambios, y `espero:`, en un solo renglón, qué va a mostrar la prueba y cuántos minutos va a parar cada quien. Abajo, un paso por renglón. Entran cuarenta.
3. Corrélo y compará:

   ```sh
   python3 simular.py correr
   ```

   Cada corrida se guarda también en `trabajo/corridas.txt`.
4. Si querés cambiar algo, cambialo y corré de nuevo. Anotá qué renglón de la salida te convenció.
5. **Predecí** qué va a decir el verificador, y comprobá:

   ```sh
   python3 revisar.py plan
   ```

   Pide tres cosas: ninguna de las expuestas le abre nada a quien entró, las demás siguen iguales, y el servicio, el agente, la copia nocturna, Iván y Lucía trabajan con las nuevas. Si el servicio o el agente pararon, tiene que estar decidido y anotado: lo escribís en la parte 5.

   `FALLA` hay que arreglarlo. `mirá` es una pregunta para vos: contestala por escrito. Vale cualquier orden que cumpla eso.
6. Probá un cambio: copiá tu plan a `trabajo/otro.txt`, mové **un solo** paso para que algo falle y escribí en `espero:` qué. Corrélo:

   ```sh
   python3 simular.py correr trabajo/otro.txt
   ```

**Para retomar:** guardá `trabajo/`.

## 5. La bitácora y el informe (20 min)

1. En `trabajo/bitacora.csv`, con las nueve columnas de la tercera lectura y las horas del simulador, que ya están en UTC, anotá:
   - una entrada `decision` con el orden elegido y su motivo. En `quien` va Marta, que lo autoriza: una de las claves es de Iván, y nadie decide solo sobre lo suyo;
   - por cada credencial expuesta, una entrada `accion` que la nombre en `que` y cite en `evidencia` el paso en que la vieja dejó de servir, como `p03`. Una entrada puede llevar varias credenciales y varios pasos: `p02 a p04`;
   - si el servicio o el agente pararon, una entrada `decision` por cada uno, que lo nombre, diga el motivo y cite el paso en que empezó el corte. El del servicio lo autoriza Marta; el del agente, Marta o Iván.
2. Completá `trabajo/informe.txt`: los minutos que estuvo cortado cada uno; por qué esas credenciales, y no solo las que estaban en `edicion`; por qué borrar una clave del archivo donde se filtró no alcanza, y qué no se sabe.
3. Comprobá esto, y después todo junto:

   ```sh
   python3 revisar.py informe
   python3 revisar.py
   ```

   El programa busca nombres, pasos y números. No lee si tus motivos son buenos: eso lo comparás con la solución.

**Para retomar:** guardá `trabajo/`.

## 6. El club de remo (20 min)

En papel y **sin ayuda**. Caso ficticio.

En un club de remo entraron a la computadora `boleteria`. El 2 de agosto de 2027, a las 10:20 UTC, la aislaron. Un agente, `avisador`, corre en otro equipo, `sede`, y les manda mensajes a los socios.

| Credencial | Tipo | Quién la usa | Qué abre | Desde dónde se lee |
| --- | --- | --- | --- | --- |
| `ssh-carga` | Clave de SSH | Bruno | `sede`, con la cuenta `carga` | `boleteria` |
| `contrasena-tesoreria` | Contraseña | Nélida | El programa de cuotas | `boleteria` |
| `sesion-tesoreria` | Sesión abierta | Nélida | El programa de cuotas | `notebook-nelida` |
| `token-avisos` | Token | `avisador` | El envío de mensajes | `sede`, con la cuenta `carga` |
| `clave-web` | Contraseña | La página del club | La base de la página | `sede`, solo con la cuenta `root` |

- La cuenta `carga` no puede usar `sudo`. `notebook-nelida` se revisó y está bien.
- Desde las 9:40, los socios reciben mensajes que piden pagar la cuota en una cuenta que no es del club. Salen unos doce cada cinco minutos. A las 10:25 **siguen saliendo**, y `avisador` no tiene anotado ninguno.
- A las 10:40, `avisador` tiene que avisar que se suspende la salida de la tarde.
- Nélida dirige el club. Dejó escrito que Bruno puede cortar al agente sin preguntar.
- Bruno está al lado de `sede` y puede usar su teclado. Cada paso lleva cinco minutos.

Son las 10:25.

1. ¿Qué credenciales están expuestas, y por qué camino?
2. ¿Qué hace Bruno primero? ¿Cambia con lo que hiciste en la radio? Decí por qué.
3. Escribí el orden completo. ¿Cuántos minutos está cortado `avisador`? ¿Cómo se avisa lo de la tarde?
4. `sesion-tesoreria` nunca estuvo en `boleteria`. ¿Hay que hacer algo con las sesiones de Nélida?
5. Escribí la entrada `decision` del corte, con sus nueve columnas.
6. Alguien escribe: «Tranquilos, ya borré `ssh-carga` de la boletería». ¿Qué le contestás?

**Para retomar:** guardá las seis respuestas antes de abrir la solución.

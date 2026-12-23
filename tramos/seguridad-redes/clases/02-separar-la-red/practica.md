# Hasta dónde llega el equipo del agente

La práctica suma 155 minutos en cinco partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 4: los textos de la clase, el `README.md` del laboratorio y la guía del NIST. Sirve para buscar cómo se escribe algo, no para que te den la cuenta hecha. En la parte 5, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Qué necesitás.** Papel, Python 3.9 o más nuevo y la carpeta del laboratorio. Si no la tenés, descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo. En la terminal, entrá en la carpeta con `cd`, que cambia de carpeta. Si el .zip quedó en Descargas y ahí lo descomprimiste, por ejemplo:

```sh
cd ~/Downloads/ciberseguridad-main/tramos/seguridad-redes/labs/02-separar-la-red
python3 alcance.py
```

El segundo comando corre el programa de la clase sin pedirle nada, y muestra cómo se usa. En Windows, escribí `python` en lugar de `python3` en todos los comandos.

`alcance.py` lee zonas y reglas escritas en un archivo y repite la cuenta de la lectura 1. **Calcula, no observa:** no abre conexiones ni mira la red de tu computadora. Junto a cada resultado anotá «calculado por un programa».

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje.

- Si `python3` no aparece, instalá Python desde los paquetes de tu sistema o desde [python.org](https://www.python.org/downloads/). Si no podés, hacé todo en papel: la solución trae las salidas reales para comparar.
- Si dice que no pudo leer un archivo, mirá con `pwd` que estés en la carpeta del laboratorio.
- Si nombra una línea, esa línea está mal escrita. El `README.md` muestra la forma.

## 1. Estar en la red no da confianza (20 min)

1. Abrí la [SP 800-207 del NIST](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-207.pdf), en inglés, y leé el §2.1, «Tenets of Zero Trust»: páginas 6 y 7 del documento, 15 y 16 en el visor de PDF. *Tenet* es un principio, y *asset* es, acá, un equipo o un servicio de la organización.
2. Contestá con el texto delante:
   - En el punto 2, ¿qué requisitos tiene que cumplir un pedido que viene de adentro de la red?
   - En el punto 3, ¿qué pasa con los demás recursos cuando te dejan entrar en uno?
   - En el punto 5, ¿qué se puede hacer con un equipo que se descubre tomado por otro (*subverted*)?
   - ¿Qué dice el primer párrafo sobre cumplir todos los principios a la vez?
3. Caso ficticio, el de toda la práctica. En una fonoteca, una biblioteca de grabaciones, alguien dice: «la notebook `admin` está en la red de trabajo, así que el servidor le puede creer». ¿Qué punto lo contradice? ¿Qué tendría que mirar el servidor?

Si la página no abre, hacé el punto 3 con la lectura 3 y anotá que quedó sin cotejar.

**Para retomar:** guardá tus respuestas.

## 2. Contar a mano (35 min)

La fonoteca digitaliza cintas viejas. Un agente lee los mensajes de los oyentes y propone cambios en el catálogo. Los equipos están en `inventario.txt`, y la red de hoy, en `redes/antes.txt`. Abrí los dos con un editor de texto. Así se lee la red:

| Línea | Qué dice |
| --- | --- |
| `zona sala: cabina` | En la zona `sala`, que es una subred, está `cabina` |
| `permite cabina -> archivo 445` | `cabina` puede abrir una conexión con `archivo`, puerto 445 |
| `permite admin -> servidores 22` | Si va el nombre de una zona, vale para todos sus equipos |

Lo que no está permitido entre zonas, el router lo descarta.

1. Dibujá las zonas y las flechas en papel.
2. **La predicción.** Completá la tabla desde `agente`, a mano:

   | Equipo | Directo, pasando por otro o no | Camino y motivo |
   | --- | --- | --- |
   | `oficina` | directo | misma subred |
   | `impresora` | | |
   | `admin` | | |
   | `catalogo` | | |
   | `archivo` | | |
   | `copias` | | |
   | `cabina` | | |

3. Compará. `recorrer` pide un archivo y el equipo del que se parte:

   ```sh
   python3 alcance.py recorrer redes/antes.txt agente
   ```

   Si una fila no coincide, buscá si te faltó una regla, un equipo de la misma subred o un paso más.
4. Los dos caminos más cortos de `agente` a `copias` tienen dos pasos. Escribilos. Si cortás uno solo, ¿qué pasa?
5. **La misma subred.** Hacé una copia de `redes/antes.txt` con el nombre `redes/mia.txt` y poné `#` al principio de cada línea que empieza con `permite`. Eso las anula. Predecí cuántos equipos se alcanzan ahora desde `agente`. Corré `recorrer` con `redes/mia.txt` y explicá el resultado en una frase.
6. Predecí la cuenta desde `cabina` en la red de hoy, y comprobala.
7. La fonoteca tiene tres subredes. ¿Qué te dijo ese número sobre lo que alcanza el agente?

**Para retomar:** guardá el dibujo, la tabla y las respuestas.

## 3. Una red que no conocés (20 min)

1. Corré `bash preparar.sh`. Arma una red al azar y la guarda en una carpeta nueva, `trabajo/`. Si no tenés Bash, por ejemplo en Windows, corré `python alcance.py preparar`.
2. Leé `trabajo/ronda.txt`. A mano, completá `trabajo/respuestas.txt`: después de los dos puntos escribí `directo`, `indirecto` (pasando por otro) o `no`.
3. Anotá cuántas esperás tener bien y corré:

   ```sh
   bash check.sh ronda
   ```

   Sin Bash, `python alcance.py comprobar ronda`. Dice qué filas revisar, sin dar la respuesta. Si no encontrás el motivo de una, corré `recorrer` con `trabajo/ronda.txt`.
4. ¿Qué error cometiste más: saltearte un equipo de la misma subred, leer una flecha al revés o frenar antes de tiempo? Si no tuviste ninguno, ¿cuál fue la fila más difícil?

Para otra ronda, cambiale el nombre a `trabajo/`.

**Para retomar:** guardá la carpeta `trabajo/` y tu respuesta al punto 4.

## 4. Repartir en zonas (45 min)

La meta: que desde `agente` **no se alcance `copias`, ni directo ni pasando por otros**, y que **todas las tareas sigan**.

1. Leé `tareas.txt`. Las ocho primeras son conexiones que hacen falta. Las dos que empiezan con `copia` admiten los dos sentidos: que el servidor mande la copia o que `copias` la vaya a buscar.
2. Mirá la red de hoy con las tareas:

   ```sh
   python3 alcance.py tareas redes/antes.txt
   ```

   ¿Qué falla: el trabajo o el alcance?
3. **En papel**, escribí qué pares de equipos no comparten ninguna tarea. Armá las zonas y las reglas. Al lado de cada regla, qué tarea la necesita. Si ninguna la necesita, sacala.
4. Pasá tu plan a `trabajo/plan.txt`. Ya tiene las zonas de hoy, para que las cambies, y ninguna regla. **Antes de comprobar**, hacé la cuenta a mano desde `agente` y anotá la lista.
5. Corré `bash check.sh plan`, o `python alcance.py comprobar plan`. Cada línea con `REVISAR` es una tarea cortada o un camino hasta `copias`.

   Corregí **una cosa por vez**. Si aparece un camino, seguilo con el dedo y preguntate cuál de sus flechas es una tarea y cuál se puede dar vuelta. Si después de tres intentos sigue igual, volvé a «Quién abre la conexión», en la lectura 2.
6. Cuando diga «Todo bien», compará tu lista con la línea que empieza con «Con estas tareas»: es lo mínimo que se puede alcanzar. Si tu plan alcanza más, decidí si lo achicás o por qué lo aceptás. Hay muchos planes que sirven. El programa solo avisa si una regla une equipos de la misma zona. Si sobra otra, no lo dice: comprobá que cada una tenga su tarea al lado.
7. Repetí la cuenta desde `copias`:

   ```sh
   python3 alcance.py recorrer trabajo/plan.txt copias
   ```

   ¿Qué pasa si alguien toma ese equipo? ¿Quién puede llegar a él en tu plan? ¿Qué harías para que una grabación arruinada no pise a la copia buena?
8. Uno de los caminos que quedan, `agente -> catalogo -> archivo`, son dos tareas. No lo podés cortar con zonas. Proponé otro control para `catalogo` o para `archivo`.

**Lo que este resultado no demuestra:** que un router tenga cargadas esas reglas, ni que las copias estén a salvo de todo. Escribí con tus palabras qué sí demuestra.

**Para retomar:** guardá `trabajo/plan.txt`, tu cuenta y las respuestas.

## 5. Las aves anilladas (35 min)

En papel y **sin ayuda**. No corras nada hasta el final. Caso ficticio.

Una estación de anillado registra aves. Tiene siete equipos: `agente`, donde un agente lee mensajes de observadores; `tableta`, para cargar cada ave; `camara`, que manda fotos; `base`, con los registros; `mapas`, un servidor web; `guarda`, para administrar, y `copias`.

Las tareas necesarias:

```text
agente -> base 443
tableta -> base 443
mapas -> base 5432
camara -> mapas 443
guarda -> base 22
guarda -> copias 22
una copia de base cada noche, en cualquiera de los dos sentidos, por el puerto 22
```

Hay dos planes. En los dos, el router descarta lo que no está escrito.

```text
Plan A
zona agente: agente
zona campo: tableta, camara
zona datos: base
zona web: mapas
zona copias: copias
zona guarda: guarda
permite agente -> base 443
permite tableta -> base 443
permite mapas -> base 5432
permite camara -> mapas 443
permite guarda -> base 22
permite guarda -> copias 22
permite base -> copias 22
```

```text
Plan B
zona trabajo: agente, tableta
zona servidores: base, mapas, camara
zona reserva: copias, guarda
permite agente -> base 443
permite tableta -> base 443
permite guarda -> base 22
permite copias -> base 22
```

Este es el informe que circula:

1. «El plan A protege mejor las copias: tiene el doble de zonas.»
2. «En el plan B, el agente no llega a la tableta: ninguna regla se lo permite.»
3. «En el plan A se borra la regla `base -> copias` y listo: no se alcanzan las copias y todo sigue andando.»
4. «En el plan B, según lo escrito, el agente no tiene un camino de conexiones hasta las copias.»
5. «El router ya aplica el plan B.»

Entregá:

- la cuenta desde `agente` en cada plan, con sus caminos;
- un dictamen de cada punto: **correcto** si lo que está escrito acá lo muestra, **equivocado** si lo contradice, **sin sustento** si no lo muestra ni lo contradice;
- cuál de los dos elegirías hoy y por qué, si lo que más importa es no perder los registros;
- un plan C que alcance menos que los dos sin cortar una tarea, y su cuenta;
- la cuenta desde `camara` en los planes A y B. ¿Cambia tu elección?
- qué no podés saber con esto.

Recién entonces compará. Los planes y las tareas están en el laboratorio:

```sh
python3 alcance.py tareas redes/anillado-a.txt tareas-anillado.txt
python3 alcance.py tareas redes/anillado-b.txt tareas-anillado.txt
```

Para probar el plan C, hacé una copia de uno de los dos archivos y cambiala.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

> **Fuente:** la parte 1 lee el §2.1 de la [SP 800-207](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-207.pdf), de Scott Rose, Oliver Borchert, Stu Mitchell y Sean Connelly, NIST, dominio público en Estados Unidos. Los casos, las redes, las tareas y el programa son propios.

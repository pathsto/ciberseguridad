# Solución: hasta dónde llega el equipo del agente

Las salidas son reales. Las dio el `probar.sh` del laboratorio, corrido el 23 de diciembre de 2026 con Python 3.14.3 en macOS. El programa calcula con reglas: muestra lo que está escrito, no una red.

## 1. Estar en la red no da confianza

- **Punto 2:** los mismos requisitos de seguridad que un pedido que viene de una red ajena. La confianza no se da automáticamente por estar en la red de la organización.
- **Punto 3:** nada. Que te autoricen en un recurso no te da acceso a otro.
- **Punto 5:** se lo puede tratar distinto, incluso negarle todas las conexiones a los recursos.
- **Primer párrafo:** que son una meta ideal, y que puede que no todos se cumplan por completo.
- **La frase de la fonoteca:** la contradice sobre todo el punto 2. El servidor tendría que mirar quién es la persona, qué necesita hacer y en qué estado está la notebook. El 3 y el 5 también sirven para contestarla. Las zonas de esta práctica cubren una parte: limitan las conexiones y no preguntan quién es.

## 2. Contar a mano

```text
Desde agente se alcanzan 6 de los otros 7 equipos, con 3 zonas
  oficina    directo: misma zona
  impresora  directo: misma zona
  admin      directo: misma zona
  catalogo   directo: regla de la línea 7
  archivo    pasando por otro: agente -> admin -> archivo; agente -> catalogo -> archivo
  copias     pasando por otro: agente -> admin -> copias; agente -> catalogo -> copias
  No se alcanzan: cabina
```

- **Los dos caminos más cortos.** `agente -> admin -> copias`: el primer paso es la misma subred, y el segundo, la regla de `admin`. `agente -> catalogo -> copias`: el primero es una regla, y el segundo, la misma subred. Si cortás uno, queda el otro. El programa muestra solo los más cortos. Hay otros más largos, como `agente -> oficina -> catalogo -> copias`: si encontraste uno de esos, también vale.
- **Sin ninguna regla** se alcanzan 3: `oficina`, `impresora` y `admin`. Ninguna regla los permitía, así que anularlas no cambia nada para ellos.
- **Desde `cabina`** son 3: `archivo` por una regla y, pasando por él, `catalogo` y `copias`, que comparten su subred.
- **Tres subredes** no dice nada sobre el alcance. Lo que lo define es quién quedó con quién y qué dejan pasar las reglas.

**Lo que la evidencia no demuestra:** que `catalogo` tenga una falla, ni que esas sean las reglas cargadas en el router.

## 3. Una red que no conocés

La ronda cambia en cada corrida, así que no hay una respuesta fija. Los errores más comunes:

- **Saltearse la misma subred.** Cada vez que llegás a un equipo, sumá primero a sus compañeros de zona y después leé las reglas.
- **Leer la flecha al revés.** `permite luces -> agente 443` no le da nada a `agente`: es `luces` quien abre.
- **Frenar antes de tiempo.** La cuenta termina cuando una vuelta entera no agrega a nadie.

## 4. Repartir en zonas

En la red de hoy andan todas las tareas y falla el alcance. Este plan es uno de los que sirven:

```text
zona escritorio: oficina, impresora
zona agente: agente
zona servidores: catalogo, archivo
zona sala: cabina
zona admin: admin
zona copias: copias

permite agente -> catalogo 443              # leer fichas y proponer
permite oficina -> catalogo 443             # consultar y corregir
permite cabina -> archivo 445               # guardar cintas
permite admin -> catalogo, archivo, copias 22   # administrar
permite copias -> servidores 22             # ir a buscar las copias
```

El final de su salida:

```text
Desde agente se alcanzan 2 de los otros 7 equipos, con 6 zonas
  catalogo   directo: regla de la línea 8
  archivo    pasando por otro: agente -> catalogo -> archivo
  No se alcanzan: oficina, impresora, cabina, admin, copias
bien     copias no se alcanza desde agente, ni directo ni pasando por otros
Con estas tareas no se puede bajar de 2: catalogo, archivo
Todo bien
```

`catalogo` y `archivo` quedaron juntos, y por eso `catalogo -> archivo 8443` no necesita una regla. Separarlos también sirve, con esa regla escrita: la cuenta desde `agente` no cambia, pero `catalogo` pasa a tener abierto un solo puerto de `archivo`.

**Otros planes que sirven,** probados con el laboratorio:

- `agente` con `oficina` e `impresora`, y el resto igual. Alcanza 4. Es defendible si no hay cómo separarlo, y hay que escribir por qué.
- `admin` y `copias` en una misma zona.
- Una zona por equipo.

**Los que no sirven:**

- Las mismas seis zonas, con `permite servidores -> copias 22`. Hay el doble de zonas que hoy y el camino `agente -> catalogo -> copias` sigue abierto.
- `agente` con `admin`: queda `agente -> admin -> copias`, porque administrar `copias` es una tarea.
- Sacar toda regla hacia y desde `copias`. No se alcanza, y tampoco hay copias de seguridad.

**Desde `copias`** se alcanzan `catalogo` y `archivo`. Es el costo de ir a buscarlas. En este plan solo `admin` puede llegar a `copias`, así que esas dos computadoras son las que más hay que cuidar. Para que una grabación arruinada no pise a la buena: guardar varias versiones, no borrar las anteriores al copiar y probar cada tanto que una se pueda restaurar.

**El camino que queda.** Una posibilidad: que `catalogo` entre en `archivo` con una cuenta que solo pueda leer. Quien tome `catalogo` podría escuchar grabaciones y no cambiarlas con esa cuenta. Otra: que lo que propone el agente quede pendiente hasta que alguien lo acepte.

**Qué demuestra:** que, si el router aplica esas reglas y nada más, desde `agente` no hay un camino de conexiones hasta `copias`, y que ninguna tarea de la lista se cortó.

## 5. Las aves anilladas

**La cuenta desde `agente`:**

```text
Desde agente se alcanzan 2 de los otros 6 equipos, con 6 zonas
  base       directo: regla de la línea 9
  copias     pasando por otro: agente -> base -> copias
  No se alcanzan: tableta, camara, mapas, guarda
```

```text
Desde agente se alcanzan 4 de los otros 6 equipos, con 3 zonas
  tableta    directo: misma zona
  base       directo: regla de la línea 6
  mapas      pasando por otro: agente -> base -> mapas
  camara     pasando por otro: agente -> base -> camara
  No se alcanzan: copias, guarda
```

**El dictamen:**

1. **Equivocado.** En el A, `base` puede abrir una conexión con `copias`, y el agente llega a `base`. La cantidad de zonas no lo cambia.
2. **Equivocado.** Están en la misma subred. No hace falta ninguna regla.
3. **Equivocado.** Las copias dejan de alcanzarse, y también dejan de hacerse: esa regla era la única manera de copiar `base`. Había que darla vuelta.
4. **Correcto.** Las dos reglas que salen de `trabajo` van a `base`, y de `servidores` no sale ninguna hacia `reserva`.
5. **Sin sustento.** Hay un plan escrito. Nada muestra qué tiene cargado el router.

**La elección.** Hoy, el B, aunque alcance más equipos: los registros se pueden recuperar si las copias quedan fuera del camino. El A deja a `base` y a `copias` al alcance del mismo equipo, así que se puede perder todo junto. Lo que pesa es qué equipo se alcanza, no cuántos.

**Un plan C.** El A con una regla dada vuelta: `permite copias -> base 22` en lugar de `permite base -> copias 22`. Desde `agente` se alcanza solo `base`, y siguen todas las tareas. Menos no se puede: el agente la necesita.

**Desde `camara`.** En el A llega a 4: `tableta`, `mapas`, `base` y `copias`. En el B, a 2: `base` y `mapas`. La elección no cambia; tiene un motivo más. En un plan C también conviene separar `camara` de `tableta`: no comparten ninguna tarea.

**Qué no se sabe:** si las reglas están cargadas, si los equipos se pueden tomar, si hay contraseñas repetidas y si las copias se pueden restaurar.

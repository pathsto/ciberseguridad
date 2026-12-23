# Solución de referencia: el vivero, cuenta por cuenta

Compará criterios, no palabras. Las salidas son de una corrida en Debian 13; en tu máquina pueden cambiar las fechas y los números de cuenta.

## 1. Leer y preparar

- **El manual:** dice que bloquear «solo evita los inicios de sesión basados en contraseña» y que se puede seguir entrando con una clave SSH. Hay que vencer también la cuenta, con `chage -E 1` o `usermod -e 1`.
- **ANSSI:** R30, sacar las cuentas que no se usan. R34, deshabilitar las cuentas de servicios: no necesitan abrir una sesión. R35, una cuenta propia y exclusiva para cada servicio. El comando es `usermod -L -e 1`: `-L` bloquea la contraseña y `-e 1` vence la cuenta. Es una combinación de los dos cierres.

## 2. La tabla

| Cuenta | Responsable | Motivo | Situación | Contraseña | Vencimiento | Prueba |
| --- | --- | --- | --- | --- | --- | --- |
| `irupe` | Irupé Sosa | Revisa turnos y planillas | bien | usable | no vence | `passwd -S`: `P`; `chage -l`: `never` |
| `teo` | Teo Maidana | Carga los avisos | falta | - | - | `getent passwd teo` no muestra nada |
| `bruno` | - | - | sobra | usable | vencida | `chage -l`: `Jun 01, 2026` |
| `turnos` | Irupé Sosa | Corre el servicio | bien | bloqueada | no vence | `passwd -S`: `L`; shell `nologin`, sin clave |
| `etiquetas` | - | Imprime etiquetas | sin responsable | bloqueada | no vence | `lista.csv`, segunda columna vacía |
| `nahuel` | - | - | sobra | bloqueada | no vence | `passwd -S`: `L`; tiene `authorized_keys` |

El responsable de `bruno` puede quedar como figura en la lista: su motivo venció, y por eso sobra igual. También va un renglón para las cuentas del sistema y otro para la tuya; el verificador no los compara.

- **`turnos` va `bien` aunque no esté vencida:** R34 pediría además vencerla. La tabla describe lo que hay: tiene responsable y motivo.
- **Los dos sentidos:** `teo` está solo en la lista y `nahuel`, solo en el equipo. Con un filtro desde 1000 se perdían `turnos` y `etiquetas`.
- **Por cuál puede entrar quien no debe:** `nahuel`. Alguien le bloqueó la contraseña y dio la baja por hecha, pero la cuenta no venció y tiene una clave. Quien tenga la parte privada puede entrar.
- **Cuál se ve abierta y está cerrada:** `bruno`. `passwd -S` muestra `P`, y la cuenta venció el 1 de junio, el día siguiente al último que trabajó.

Son dos errores opuestos, y salen de mirar un comando solo.

## 3. Las puertas

| Estado de `prueba` | Contraseña por SSH | Clave por SSH | `su` |
| --- | --- | --- | --- |
| 1. Recién creada | entra | entra | entra |
| 2. Contraseña bloqueada | no | **entra** | no |
| 3. Bloqueada y vencida | no | no | no |
| 4. Vencida, con la contraseña desbloqueada | no | no | no |

- **La sesión abierta** contestó `prueba` después de vencer la cuenta. Se cortó recién con `pkill`.
- **Para qué sirve la fila 4:** en la 3 hay dos cierres a la vez, y no se sabe cuál frenó a la contraseña. En la 4 la contraseña es buena y tampoco entra: la frenó el vencimiento.
- **El registro:** el rechazo por la contraseña dice `Failed password for prueba`. El de la cuenta dice `Access denied for user prueba by PAM account configuration`, y aparece también en la fila 4 con la contraseña correcta, sin ningún `Failed password`: pasó la primera pregunta y no la segunda.
- **Qué no demuestra:** que no haya otras entradas. Se probaron tres. root puede seguir actuando con esa cuenta, y un programa que no pase por PAM no mira el vencimiento.

## 4. Antes de borrar

- **Afuera de su carpeta** había dos: `/srv/vivero-quintral/notas.txt` y `/var/tmp/prueba-copia.txt`. Una razonable: las notas pasan a Irupé, que lleva las planillas, y la copia vieja se borra. Vale otra, si dice por qué.
- **Después de `userdel`**, `ls -l` muestra el número en lugar del nombre. `-nouser` encuentra los mismos archivos, incluidos los de `/home/prueba`, porque `userdel` sin `-r` no borra la carpeta. `-user prueba` no sirve porque ese nombre ya no existe.
- **`teo` recibió el mismo número** que tenía `prueba`, y pasó a ser dueño de `notas.txt`, que tenía permisos `rw-------`. No lo decidió nadie: `useradd` tomó el número que seguía. Lo que se hizo a propósito es borrar la cuenta sin resolver sus archivos; en una baja de verdad, eso va antes.

## 5. En regla

1. `sudo usermod -L -e 1 nahuel`. La prueba: `chage -l nahuel` muestra `Jan 02, 1970`. Con `prueba` viste que ese estado frena las tres puertas en este equipo, con esta configuración de SSH. No probaste la clave de Nahuel: es una conclusión por parecido, y conviene decirlo así. Si su clave estuviera en otra cuenta, vencer `nahuel` no la frenaría.
2. `macetas.txt`, un pedido de marzo. Le preguntaría a Irupé, que está a cargo.
3. En la tabla no cambia nada hoy: la lista sigue sin nombrar a nadie. Lo que cambia es la decisión, porque el motivo terminó en agosto. El orden: que Irupé corrija la lista, cerrar la cuenta, ver que nada la use, buscar sus archivos y borrarla. `etiquetas` no tiene ninguno.
4. `nahuel` pasa a `vencida` y sigue en `sobra`, porque todavía existe. `teo` pasa a `bien`, con la contraseña `bloqueada` y `no vence`: `useradd` la crea sin una contraseña usable, y nadie puede entrar hasta que se le ponga una.
5. `comm -13` no tiene que mostrar nada.

## 6. El taller de relojes

1. **Hoy:** `mirta`, con contraseña o con su clave; `ramiro`, con contraseña, porque la fecha es el primer día cerrado y hoy es su último día; `copias`, con su clave. `sergio` no entra por ninguno de los dos caminos. **Pasado mañana:** los mismos menos `ramiro`, que quedó cerrado sin que nadie hiciera nada.
2. **Se rompe la copia de las fotos.** `copias` tiene la contraseña bloqueada porque no la necesita: entra con una clave. Vencerla corta esa entrada. Se ve en dos datos juntos: el motivo dice que recibe algo cada noche desde otra computadora, y tiene `authorized_keys`. La `L` es la misma que la de `sergio` y quiere decir algo distinto en cada caso.
3. Preguntarle a Mirta quién es y si algo la usa; vencerla, que no saca nada que hoy funcione por esos dos caminos y evita que una clave agregada mañana la abra; revisar los 340 archivos y darles dueño; borrarla al final.
4. Por ejemplo: que `copias` ya no reciba nada desde hace meses, que un programa corra como `sergio`, o que el servidor de SSH acepte ingresos por otro camino. Vale cualquiera que diga qué respuesta cambia.

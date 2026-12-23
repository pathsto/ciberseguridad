# ¿Quién está en mi red?

**Ayuda permitida: documentación** en las partes 1 a 4: los textos de la clase, el capítulo del libro y la guía de `ipaddress`. Sirve para buscar cómo se escribe algo, no para que te den el resultado. En la parte 5, **sin ayuda**. Todo es gratis y sin cuenta.

Son 180 minutos en cinco partes: podés cortar al terminar cualquiera y seguir otro día con lo que guardaste en «Para retomar».

Las cuentas se hacen **a mano**, en papel. Python entra después, para contrastar. **Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

Nada de esto toca una red: ningún programa abre una conexión ni cambia la configuración de tu máquina. Todos los casos son ficticios.

**Qué necesitás.** Python 3 (`python3 --version`; en Windows puede ser `py --version`) y una copia de este camino, con `git clone https://github.com/pathsto/ciberseguridad`. Podés hacerlo en tu computadora o en la máquina virtual del tramo de Arquitectura.

**Si algo falla:**

- Si no tenés Python o no lo podés instalar, hacé las mismas cuentas y comprobá de otra manera. En la parte 2, escribí en binario el número donde cae el corte. En las partes 3 y 4, armá una tabla con la primera y la última dirección de cada red y revisá las cuatro condiciones. Anotá «calculado», no «ejecutado».
- Si `reparto.py` dice que no pudo leer algo, no es un error de tu reparto: revisá el nombre del archivo y que cada renglón tenga un nombre, un espacio y una red con prefijo.
- Si tu cuenta y el programa no coinciden, no cambies tu cuenta para que dé: buscá primero en qué paso se separan.

## 1. A mano y en binario (30 min)

1. Pasá a binario, con ocho lugares: 192, 40, 96, 130 y 7. Volvé cada uno a decimal para comprobarlo.
2. Pasá a decimal: `10101000`, `00010000` y `11111100`.
3. Para cada dirección, anotá la primera y la última dirección de su red:
   - `192.168.10.75/27`
   - `192.168.10.75/28`
   - `10.44.13.200/21`
4. En [Computer Networks: A Systems Approach, §3.3.5](https://book.systemsapproach.org/internetworking/basic-ip.html#subnetting-and-classless-addressing), en inglés, leé desde «What subnetting means to a host» hasta la tabla 12, y el párrafo que empieza con «CIDR requires a new type of notation». Si aparece «class B» o «class C», seguí de largo: son tamaños fijos de un esquema anterior y no hacen falta.
   - ¿Qué dos datos tiene configurados el equipo H1? Escribilos con la notación de la barra.
   - El libro hace la cuenta de H1 hacia H2. Hacé vos la de H2 hacia H1, con la misma máscara.
   - El libro dice que todos los equipos de una red se configuran con la misma máscara. ¿Algún paso de la cuenta comprueba que sea así?

   Si la página del libro no abre, seguí con la parte 2, que usa solo las lecturas, y anotá que el punto 4 quedó sin hacer.

**Para retomar:** guardá las tres redes y las respuestas sobre el libro.

## 2. Seis pares, dos preguntas cada uno (45 min)

Para cada par, contestá por separado: ¿A ve a B en su red? ¿B ve a A en la suya? Anotá la red de cada uno, de la primera a la última dirección. Completá la tabla entera antes de usar Python.

| Par | A | B | ¿A ve a B? | ¿B ve a A? |
| --- | --- | --- | --- | --- |
| 1 | `192.168.33.70/26` | `192.168.33.120/26` | | |
| 2 | `192.168.33.130/25` | `192.168.33.120/25` | | |
| 3 | `10.7.12.40/22` | `10.7.15.200/22` | | |
| 4 | `172.20.5.10/16` | `172.20.200.10/24` | | |
| 5 | `192.168.33.10/27` | `192.168.33.20/28` | | |
| 6 | `10.7.1.5/24` | `10.7.1.9/28` | | |

1. Abrí Python con `python3` y escribí esta función. `ip_interface` guarda una dirección con su prefijo: `.ip` es la dirección y `.network`, su red.

   ```python
   from ipaddress import ip_interface

   def lo_ve_en_su_red(propia, otra):
       return ip_interface(otra).ip in ip_interface(propia).network

   ```

2. ¿Por qué la función usa el prefijo de `propia` y no el de `otra`? Contestalo antes de seguir.
3. Probala con el caso de la lectura 2: `lo_ve_en_su_red('192.168.10.20/24', '192.168.10.200/25')`. Después cambiá las dos de lugar. Si no da `True` y `False`, revisá la función antes de usarla.
4. Comprobá las doce casillas. En cada una que no coincida, mirá `ip_interface('…').network` y encontrá en qué paso te equivocaste.
5. En los pares donde no están de acuerdo, decí a quién le entrega cada uno su paquete. ¿Con qué dato sabrías cuál de los dos tiene mal el prefijo?
6. En el par 6 los prefijos son distintos y los dos se ven. Encontrá una dirección, con /24, que A vea en su red y B no. Comprobala.

**Para retomar:** guardá la tabla con tus predicciones y lo que dio Python.

## 3. Tres redes para la escuela (50 min)

La escuela de música tiene el bloque `192.168.40.0/24` y necesita tres redes, unidas por un router:

| Red | Equipos, sin contar el router |
| --- | --- |
| `aulas` | 90 |
| `oficina` | 40 |
| `visitas` | 20 |

1. **A mano:** decidí el prefijo de cada red y dónde empieza. Anotá la primera dirección, la última y cuántas se pueden asignar. Revisá las cuatro condiciones de la lectura 3, una por una.
2. Prepará el laboratorio:

   ```sh
   cd ciberseguridad/tramos/redes/labs/02-direcciones-y-prefijos
   bash preparar.sh
   ```

3. Escribí tu reparto en `trabajo/escuela.txt`, un renglón por red: el nombre, un espacio y la red con su prefijo. Anotá qué esperás que conteste el programa y comprobalo:

   ```sh
   python3 reparto.py casos/escuela.txt trabajo/escuela.txt
   ```

   El programa no compara con una respuesta guardada: comprueba las condiciones.
4. **Otro reparto.** Armá uno distinto, también válido, en el que `aulas` no ocupe el mismo lugar. Guardalo en `trabajo/escuela-2.txt` y comprobalo con el mismo comando, cambiando el nombre del archivo.
5. **Rompelo a propósito.** Copiá tu primer reparto en `trabajo/roto.txt` y hacé estos tres cambios, de a uno, volviendo al original entre uno y otro:
   - que `oficina` empiece en un lugar donde no puede empezar;
   - que `visitas` quede adentro de `oficina`;
   - que `oficina` tenga un prefijo un bit más largo.

   Antes de cada prueba, escribí qué aviso o avisos esperás. Si aparece uno que no esperabas, o falta uno que sí, explicá por qué.
6. Compará dos opciones para `visitas`: /26 y /27. ¿Cuál conviene si `visitas` puede pasar a 45 equipos? ¿Y si puede hacer falta una cuarta red, de 20? Elegí una y escribí qué perdés con ella.

**Para retomar:** guardá los tres archivos de `trabajo/` y tus predicciones.

## 4. Una cooperativa, justo (25 min)

Una cooperativa que envasa miel tiene el bloque `10.20.8.0/23` y tres redes unidas por un router: `planta`, 126 equipos; `oficina`, 62; `camaras`, 30.

Hacé el reparto a mano, escribilo en `trabajo/cooperativa.txt`, anotá qué esperás y comprobalo:

```sh
python3 reparto.py casos/cooperativa.txt trabajo/cooperativa.txt
```

Después contestá: la cooperativa quiere sumar una cuarta red, para 30 equipos, sin mover ninguna de las otras tres. ¿Entra en tu reparto? Mostralo con las direcciones que quedan libres.

Terminá con `bash check.sh`, que comprueba los dos archivos. Sale con 0 solo si los dos cumplen.

**Para retomar:** guardá el reparto y la respuesta sobre la cuarta red.

## 5. El plano del club (30 min)

En papel, sin ayuda y sin Python. Caso ficticio.

Un club de barrio tiene el bloque `172.20.0.0/22`. Este es el plano, que se revisó y es el que vale:

| Red | Plano | Router |
| --- | --- | --- |
| Canchas | `172.20.0.0/23` | `172.20.0.1` |
| Bar | `172.20.2.0/25` | `172.20.2.1` |
| Cámaras | `172.20.2.128/26` | `172.20.2.129` |

Esto es lo que tiene configurado cada equipo:

| Equipo | Red que le toca | Dirección | Router por omisión |
| --- | --- | --- | --- |
| `turnos` | Canchas | `172.20.1.250/23` | `172.20.0.1` |
| `control` | Canchas | `172.20.0.30/23` | `172.20.0.1` |
| `molinete` | Canchas | `172.20.0.12/24` | ninguno |
| `caja` | Bar | `172.20.2.100/25` | `172.20.2.1` |
| `heladera` | Bar | `172.20.2.127/25` | `172.20.2.1` |
| `camara-1` | Cámaras | `172.20.2.190/26` | `172.20.2.129` |
| `camara-2` | Cámaras | `172.20.2.200/26` | `172.20.2.129` |

El encargado cuenta: «`control` habla bien con el molinete. `turnos` le manda un pedido y nunca recibe la respuesta. Para mí el problema es `turnos`, que tiene un número raro: 1.250, cuando los otros dos empiezan con 0. Le pongo `172.20.0.250` y listo». En el registro del molinete figuran los pedidos de `turnos`, con su dirección.

1. Explicá por qué `control` se comunica con el molinete y `turnos` no. Decí en qué sentido se corta.
2. ¿Lo que propone el encargado haría que `turnos` y el molinete se comuniquen? ¿Arregla la causa? Buscá una dirección válida de Canchas que seguiría con el problema.
3. Revisá los siete equipos contra el plano. Para cada uno que esté mal, escribí la evidencia y el cambio más chico que lo corrige. Separá lo que el plano prueba que está mal de lo que habría que preguntar.
4. ¿Qué mirarías después de corregir, y en qué equipos, para afirmar que quedó bien?

**Para retomar:** guardá tu dictamen con la evidencia de cada equipo.

---

Cuando termines, pegá tus tablas, los repartos, lo que contestó el programa y tu dictamen de la parte 5. Después podés abrir la resolución de referencia.

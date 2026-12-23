# Las notas del club de planeadores

Caso ficticio. Un club de planeadores hizo el inventario de la red de su hangar. La oficina está en otra subred, del otro lado del router. Estos son los datos.

**El plano:**

| Equipo | Dirección | MAC | Dueño |
| --- | --- | --- | --- |
| `hangar` | 192.168.72.10 | 02:00:00:72:00:10 | Tobías |
| `meteo` | 192.168.72.20 | 02:00:00:72:00:20 | Lía |
| `camara` | 192.168.72.31 | 02:00:00:72:00:31 | Lía |

**`sudo ss -ltunp` en `hangar` y en `meteo`**, sin las columnas de las colas:

```text
hangar
tcp   LISTEN       0.0.0.0:22        0.0.0.0:*    users:(("sshd",pid=612,fd=6))
tcp   LISTEN     127.0.0.1:3306      0.0.0.0:*    users:(("mariadbd",pid=733,fd=21))
tcp   LISTEN 192.168.72.10:445       0.0.0.0:*    users:(("smbd",pid=750,fd=29))
tcp   LISTEN             *:8000            *:*    users:(("python3",pid=801,fd=3))

meteo
udp   UNCONN       0.0.0.0:514       0.0.0.0:*    users:(("rsyslogd",pid=590,fd=5))
tcp   LISTEN       0.0.0.0:22        0.0.0.0:*    users:(("sshd",pid=604,fd=6))
```

**Tareas de los últimos doce meses:** la oficina abre las carpetas de `hangar` (smbd); el programa de reservas, que corre en `hangar`, guarda datos en su base (mariadbd); `hangar` le manda sus registros a `meteo` (rsyslogd); Tobías administra los dos por SSH.

**Préstamos y vecinos**, del router:

```text
1796339520 02:00:00:72:00:31 192.168.72.35 camara *
1796341100 02:00:00:72:00:c4 192.168.72.58 tablet *

192.168.72.10 lladdr 02:00:00:72:00:10 REACHABLE
192.168.72.20 lladdr 02:00:00:72:00:20 STALE
192.168.72.31 FAILED
192.168.72.35 lladdr 02:00:00:72:00:31 REACHABLE
192.168.72.58 lladdr 02:00:00:72:00:c4 REACHABLE
```

**Intentos TCP desde la oficina:** `hangar` 22 y 445, `succeeded!`; `hangar` 3306, `Connection refused`; `hangar` 8000, `timed out`; `meteo` 22, `succeeded!`.

Alguien te pasa estas notas. Están ordenadas y suenan seguras. **Tres de las nueve están equivocadas.**

Para cada nota, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo mostraría. Para las correctas, escribí qué las sostiene.

> **Notas**
>
> 1. `mariadbd` espera solo a programas de `hangar`. El rechazo que recibió la oficina coincide con eso.
> 2. `camara` está anotada. Lo que quedó viejo es su dirección: en los préstamos y en los vecinos, su MAC tiene la .35.
> 3. El programa del 8000 escucha solo en `hangar`: por eso el intento desde la oficina quedó sin respuesta.
> 4. El 445 tiene una tarea, así que se queda. Limitar quién llega a él es el paso siguiente.
> 5. El 514 de `meteo` no aparece en los intentos. Eso no dice que esté cerrado: se probó TCP y ese servicio es UDP.
> 6. El equipo de la .58 es una tableta: el router reconoció el aparato y le puso ese nombre en los préstamos.
> 7. Sin `sudo`, el listado de `hangar` podría traer los mismos puertos y no decir de qué programa es cada uno.
> 8. Si el router descarta lo que va al 8000, ningún otro equipo llega. Apagar ese programa no agrega nada.
> 9. Ninguna tarea usa el 8000. Antes de apagarlo hay que preguntarle a Tobías, porque la lista puede tener huecos.

# Solución: un equipo que se puede volver a comprobar

Tu script puede ser distinto. Lo que tiene que coincidir es lo que ve y lo que admite no haber visto: eso prueba `check.sh`.

## Parte 1

- **Menos piezas:** hay menos superficie de ataque, y vigilar es más accesible porque hay menos componentes que seguir.
- **Atravesar una barrera** deja señales, alarmas o mensajes de registro. Sirven para detectar algo sospechoso y reaccionar, y también para reparar, porque dan contexto.
- **La suma de `dpkg --verify`** está en el mismo disco, en `/var/lib/dpkg/info`. Quien consigue root puede cambiar el archivo y también su suma.
- **La base de AIDE** conviene guardarla en un medio de solo lectura. Protege contra quien consiguió root y podría reemplazarla. Tu `decidido.json` tiene el mismo problema.

## Parte 2

Estas son las filas que faltaban. El orden no importa.

```json
{
  "claves": {
    "malvina SHA256:zKEbmuPt+6ynIri/e9EX9e8N6F6/wBRAFNu5hgfwiOw": "sin límites",
    "selva SHA256:c8u/kFiLO9iyPSp1xVHGfPXksELuNLB4wN0YuXWuW4c": "restrict,command=\"/usr/local/bin/ver-agenda\"",
    "dardo SHA256:IIJEO6fxqNISAS5lXoNk6kDlJK0PjQ6+VnP3qPoDBf0": "sin límites"
  },
  "servicios": {
    "copia-agenda.service ActiveState": "inactive",
    "copia-agenda.service NeedDaemonReload": "no",
    "copia-agenda.service NoNewPrivileges": "yes",
    "copia-agenda.service ProtectSystem": "strict",
    "copia-agenda.service UnitFileState": "static",
    "copia-agenda.service User": "agenda",
    "agenda.service ActiveState": "active",
    "agenda.service NeedDaemonReload": "no",
    "agenda.service NoNewPrivileges": "yes",
    "agenda.service ProtectSystem": "strict",
    "agenda.service UnitFileState": "enabled",
    "agenda.service User": "agenda"
  },
  "tareas": {
    "/etc/cron.d/tornavira": "0 6 * * 1 agenda /usr/bin/cp /srv/tornavira/agenda.csv /var/lib/copias-agenda/semana.csv",
    "copia-agenda.timer ActiveState": "active",
    "copia-agenda.timer OnCalendar": "*-*-* 02:30:00",
    "copia-agenda.timer UnitFileState": "enabled"
  },
  "registros": {
    "MaxRetentionSec": "90day",
    "Storage": "persistent",
    "agenda deja registro": "sí"
  }
}
```

- La clave vieja de Dardo **no** va: `decisiones.md` dice una sola clave por persona, y es otra.
- Elvio no tiene fila en `claves`. Si apareciera una, saldría como `esperado: nada`.
- `copia-agenda.service` está `inactive` casi siempre: arranca, copia y termina.

## Parte 3

Como se entrega, el script dice que cuatro áreas no se pudieron comprobar y termina con 2. No puede decir «todo bien»: no sabe nada de ellas.

```python
def claves(e):
    visto = {}
    for renglon in e.leer("/etc/passwd").splitlines():
        partes = renglon.split(":")
        nombre, carpeta = partes[0], partes[5]
        texto = e.leer(carpeta + "/.ssh/authorized_keys")
        if texto is None:
            continue
        for clave in renglones(texto):
            limites, huella = partir_clave(clave)
            visto[f"{nombre} {huella}"] = limites or "sin límites"
    return visto


def servicios(e):
    visto = {}
    for nombre in e.listar("/etc/systemd/system"):
        if nombre.endswith(".service"):
            for renglon in e.correr("systemctl", "show", nombre, "-p", PROPIEDADES).splitlines():
                propiedad, valor = renglon.split("=", 1)
                visto[f"{nombre} {propiedad}"] = valor
    return visto


def tareas(e):
    visto = {"/etc/crontab": " | ".join(renglones(e.leer("/etc/crontab")))}
    for carpeta in ("/etc/cron.d", "/var/spool/cron/crontabs"):
        for nombre in e.listar(carpeta):
            ruta = f"{carpeta}/{nombre}"
            visto[ruta] = " | ".join(renglones(e.leer(ruta)))
    for nombre in e.listar("/etc/systemd/system"):
        if nombre.endswith(".timer"):
            horas = [r for r in e.correr("systemctl", "cat", nombre).splitlines() if r.startswith("OnCalendar=")]
            visto[f"{nombre} OnCalendar"] = " | ".join(r.split("=", 1)[1] for r in horas)
            for renglon in e.correr("systemctl", "show", nombre, "-p", "UnitFileState,ActiveState").splitlines():
                propiedad, valor = renglon.split("=", 1)
                visto[f"{nombre} {propiedad}"] = valor
    return visto


def registros(e):
    visto = {"Storage": "sin decir", "MaxRetentionSec": "sin decir"}
    for renglon in renglones(e.correr("systemd-analyze", "cat-config", "systemd/journald.conf")):
        campo, _, valor = renglon.partition("=")
        if campo in visto:
            visto[campo] = valor
    texto = e.correr("journalctl", "-u", "agenda.service", "-n", "1", "-o", "cat")
    visto["agenda deja registro"] = "sí" if texto.strip() else "no"
    return visto
```

- En `claves`, `continue` saltea las cuentas sin archivo. También anda sin ese `if`, porque `renglones(None)` da una lista vacía.
- La huella va en el nombre de la fila. Si usás solo la cuenta, dos claves de la misma persona se pisan y ves una.
- En `registros`, cada vuelta reemplaza el valor anterior: queda el último, que es el que usa systemd. Si te quedás con el primero, un archivo agregado al final no se nota.
- `journalctl -o cat` sin permiso no muestra nada, no avisa y termina bien. Por eso `equipo.py` mira aparte si la cuenta puede leer el registro del sistema, y si no, avisa con `NoPude`. En la primera versión del laboratorio no lo hacía, y el informe decía que `agenda` no dejaba registro.
- **Atrapar `NoPude` y seguir** es el error más caro. El script anda, y sin permiso dice «igual» o «no hay nada».

## Parte 4

**Sin permiso** no se pueden comprobar cuentas (`/etc/shadow`), sudo (`/etc/sudoers`), claves (las carpetas de otras cuentas), tareas (los crontab de cada persona) ni registros. Servicios y versiones sí. La última línea dice de qué áreas el informe no dice nada.

**La diferencia que ya estaba** es una segunda clave en la cuenta de Dardo, con el comentario `dardo@notebook-anterior`. Rompe la decisión 7. El comentario sugiere que es de una computadora que ya no usa, y no lo prueba: cualquiera escribe un comentario. Para quitarla no hace falta saberlo, porque lo decidido es una sola clave.

Si la línea de base se hubiera copiado del equipo, esa clave habría quedado como esperada, y ninguna revisión la habría mostrado.

**La copia afuera** te protege de quien consiga root en ese equipo y cambie la lista o el script para que todo dé igual. No te protege de quien pueda cambiar también la copia.

## Parte 5

Tus cambios salieron al azar. Esta tabla tiene todos los posibles: buscá los tuyos.

| Área | Qué cambió | Decisión | ¿La rompe? |
| --- | --- | --- | --- |
| cuentas | La cuenta de Elvio ya no vence | 3 | Sí |
| cuentas | Hay una cuenta nueva, `soporte` | 4 | Sí |
| cuentas | La terminal de Malvina es dash | 1 | No |
| sudo | La regla de Dardo también permite parar `agenda` | 5 | Sí |
| sudo | Selva está en el grupo `sudo` | 6 | Sí |
| sudo | La misma regla de Dardo, en un archivo con otro nombre | 5 | No |
| claves | Malvina tiene una clave más | 7 | Sí |
| claves | La clave de Selva perdió sus límites | 8 | Sí |
| claves | Dardo tiene una clave más en `authorized_keys2` | 7 | Sí, y el script no la ve |
| servicios | `agenda` corre como root por un archivo agregado | 9 | Sí |
| servicios | Hay un servicio de más, `avisos` | 10 | Sí |
| servicios | Cualquiera puede cambiar `agenda.py` | 15 | Sí, y el script no lo ve |
| tareas | Dardo tiene una tarea de cron propia | 12 | Sí |
| tareas | El temporizador de la copia está apagado | 11 | Sí |
| tareas | La copia corre a las 3:45 | 11 | No |
| tareas | Hay un programa nuevo en `/etc/cron.daily` | 12 | Sí, y el script no lo ve |
| versiones | `sudo` está retenido y no se va a actualizar | 13 | Sí |
| registros | El journal se guarda un solo día | 14 | Sí |

- **Una regla mudada** aparece como dos filas: una donde se esperaba y no está, y otra donde está y no se esperaba. Es un cambio solo, y no rompe nada si el texto es el mismo. Un temporizador apagado también da dos.
- **El orden.** Primero, lo que se está perdiendo o abre una entrada: los registros de un día, una clave de más, un permiso de root. Después, lo demás. Vale otro orden si tiene un motivo.
- **Los dos lados.** Para una clave, que la que sobra no esté y que la decidida siga. Para la regla de sudo, que `sudo -l -U dardo` muestre un solo comando. Para `agenda`, que atienda **y** que `ps` diga `agenda`. Si borraste el agregado y no reiniciaste, el informe da igual y el proceso sigue como root: son las salidas D.
- **Lo que no rompe** se puede dejar, con la fila nueva en `decidido.json` y el motivo, o volver atrás. `check.sh` acepta las dos.
- **El cambio que no viste.** Tu informe no mentía: decía que las filas que miró estaban igual. El problema aparece cuando se lee como «no cambió nada».

La fila que falta depende de tu cambio:

| Qué cosa | Cómo tiene que estar | Por qué | Qué queda libre |
| --- | --- | --- | --- |
| `.ssh/authorized_keys2` de cada cuenta | No existe | `sshd` también lee ese archivo | Nada |
| `/opt/tornavira/agenda.py` | `644 root root` | Quien lo cambia decide qué corre el servicio | Nada |
| `/etc/cron.daily` y sus parecidas: `hourly`, `weekly`, `monthly` | Solo lo que traen los paquetes | Cron corre todo lo que haya ahí | Lo que agregue un paquete instalado |

## Parte 6

**La otra ronda** se revisa con la misma tabla.

**El museo:**

1. **Equivocado.** La copia pasó de las 2:00 a las 4:30, y A deja libre la hora entre las 0:00 y las 6:00. C muestra una diferencia, no una decisión rota.
2. **Equivocado.** C dice `NO PUDE` en claves: ese informe no muestra nada sobre ellas. Dos horas después, D encontró una de más.
3. **Correcto.** B miró ese archivo con permiso el 10 y la clave no estaba. D la encontró el 17.
4. **Sin sustento.** Está en la cuenta de Gaspar, y ninguna constancia dice quién la puso. Pudo ser Gaspar, alguien que entró a su cuenta o alguien con root.
5. **Correcto.** E lo muestra: la cuenta, la clave y la hora. No dice qué persona fue.
6. **Sin sustento.** D muestra lo que dice la unidad, y B aclara que el script no mira los procesos. Puede ser cierto; nadie lo miró.

**Qué se hace:** primero la clave, porque abre una entrada y alguien ya la usó. Antes de borrarla se guardan el informe D y el registro de ingresos, y se busca qué hizo esa sesión. Si la sesión sigue abierta, sacar la clave no la cierra. Después, el horario: se anota en la línea de base o se vuelve atrás.

**Cómo se comprueba:** `ssh-keygen -lf` sobre el archivo muestra una sola huella, la decidida; Gaspar entra con su clave. Para probar que `Qe7…` se rechaza hace falta su parte privada. Si nadie la tiene, alcanza con decir eso y mostrar que no está en ninguno de los archivos que lee `sshd`.

**Qué no se puede saber:** quién agregó la clave y cuándo exactamente, qué hizo la sesión del 15, y si hay otra clave en un archivo que el script no mira. E muestra que nadie más entró con una clave que no fuera de las decididas en esa semana.

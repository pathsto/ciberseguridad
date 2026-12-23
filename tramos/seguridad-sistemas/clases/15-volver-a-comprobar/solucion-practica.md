# borrador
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
    texto = e.correr("journalctl", "-u", "turnos.service", "-n", "1", "-o", "cat").strip()
    visto["turnos deja registro"] = "no" if texto in ("", "-- No entries --") else "sí"
    return visto
```

```json
{
  "claves": {
    "irupe SHA256:zKEbmuPt+6ynIri/e9EX9e8N6F6/wBRAFNu5hgfwiOw": "sin límites",
    "rocio SHA256:c8u/kFiLO9iyPSp1xVHGfPXksELuNLB4wN0YuXWuW4c": "restrict,command=\"/usr/local/bin/ver-turnos\"",
    "teo SHA256:IIJEO6fxqNISAS5lXoNk6kDlJK0PjQ6+VnP3qPoDBf0": "sin límites"
  },
  "servicios": {
    "copia-turnos.service ActiveState": "inactive",
    "copia-turnos.service NeedDaemonReload": "no",
    "copia-turnos.service NoNewPrivileges": "yes",
    "copia-turnos.service ProtectSystem": "strict",
    "copia-turnos.service UnitFileState": "static",
    "copia-turnos.service User": "turnos",
    "turnos.service ActiveState": "active",
    "turnos.service NeedDaemonReload": "no",
    "turnos.service NoNewPrivileges": "yes",
    "turnos.service ProtectSystem": "strict",
    "turnos.service UnitFileState": "enabled",
    "turnos.service User": "turnos"
  },
  "tareas": {
    "/etc/cron.d/vivero-quintral": "0 6 * * 1 turnos /usr/bin/cp /srv/vivero-quintral/turnos.csv /var/lib/copias-turnos/semana.csv",
    "copia-turnos.timer ActiveState": "active",
    "copia-turnos.timer OnCalendar": "*-*-* 02:30:00",
    "copia-turnos.timer UnitFileState": "enabled"
  },
  "registros": {
    "MaxRetentionSec": "90day",
    "Storage": "persistent",
    "turnos deja registro": "sí"
  }
}
```

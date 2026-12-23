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
    texto = e.correr("journalctl", "-u", "agenda.service", "-n", "1", "-o", "cat").strip()
    visto["agenda deja registro"] = "no" if texto in ("", "-- No entries --") else "sí"
    return visto
```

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

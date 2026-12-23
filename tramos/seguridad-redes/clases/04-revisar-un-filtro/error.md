# Las notas de la revisión

Caso ficticio. Quien revisó el filtro del criadero de truchas cargó uno nuevo y dejó estas notas. La red es la de las lecturas: `gerencia` (`10.58.10.10`) está en `oficina`; `sonda` (`10.58.20.11`) y `comedero` (`10.58.20.12`), en `estanques`; `registro` (`10.58.30.20`) y `alarmas` (`10.58.30.25`), en `servicios`. Todos tienen también IPv6, menos `comedero`. El filtro nuevo es `criadero/nuevo.nft`, en el laboratorio. Acá va sin `counter` ni `comment`:

```text
table inet filtro {
    chain forward {
        type filter hook forward priority filter; policy drop;
        ct state established,related accept                                                                # 1
        iifname "estanques" ip saddr != 10.58.20.0/24 drop                                                 # 2
        iifname "oficina" ip saddr != 10.58.10.0/24 drop                                                   # 3
        iifname "estanques" ip saddr 10.58.20.11 ip daddr 10.58.30.20 tcp dport 8080 accept                # 4
        iifname "estanques" ip6 saddr 2001:db8:58:20::11 ip6 daddr 2001:db8:58:30::20 tcp dport 8080 accept   # 5
        iifname "estanques" ip saddr 10.58.20.12 ip daddr 10.58.30.25 tcp dport 9000 accept                # 6
        iifname "oficina" ip daddr 10.58.30.20 tcp dport 8080 accept                                       # 7
        iifname "oficina" ip6 daddr 2001:db8:58:30::20 tcp dport 8080 accept                               # 8
    }
}
```

El de antes es `criadero/actual.nft`. Es la salida de `nft list ruleset`, tal cual, más unos comentarios con `#`.

**Tres de las nueve notas están equivocadas.**

Para cada una, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: una conexión, qué esperás que decida el filtro y, si lo corriste, qué dio. Para las correctas, escribí qué la sostiene.

La prueba se corre así, desde la carpeta del laboratorio. Los cuatro últimos datos son la interfaz por la que entra, el origen, el destino y el puerto:

```sh
python3 revisar.py decide criadero criadero/nuevo.nft estanques 10.58.20.11 10.58.30.20 8080
```

> **Notas de la revisión**
>
> 1. Saqué la regla vieja que descartaba de `comedero` a `registro`. Con el permiso amplio ya achicado, esa conexión la frena la política.
> 2. La regla 6 está mal escrita. Probé desde `gerencia` una conexión a `alarmas`, puerto 9000, y no pasó.
> 3. Si `comedero` usara la dirección de `sonda`, podría mandar mediciones falsas a `registro`. Este filtro no lo evita.
> 4. Con la regla 3, nadie que entre por `oficina` llega a `registro` con una dirección de otra red.
> 5. Si se saca la regla 2, hoy no pasa nada nuevo: las reglas 4 y 6 ya nombran el origen. La 2 igual sirve, porque cuenta esos intentos y cubre lo que se agregue.
> 6. Si se saca la regla 3, en cambio, sí pasa algo nuevo: la 7 no nombra el origen.
> 7. Después de cargar el filtro, probé cada fila con una conexión nueva. Una que ya estaba abierta podía seguir andando por la regla 1.
> 8. Para volver atrás alcanza con `nft -f criadero/actual.nft`: lo que muestra `nft list ruleset` se puede volver a cargar, y queda el filtro de antes.
> 9. Puse motivo, dueño y fecha con `comment` y no con `#`, porque lo que va después de `#` no queda guardado en el router.

La próxima persona va a trabajar con estas notas: lo que no corrijas, lo va a creer.

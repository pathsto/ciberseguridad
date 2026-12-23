# Las notas del router

Caso ficticio. Quien configuró el router de la librería dejó estas notas para la próxima persona. La red es la de las lecturas: `caja` (`192.168.30.20`), `tableta` (`192.168.30.21`), `catalogo` (`192.168.30.80`), con IPv4 e IPv6, y `203.0.113.5` por afuera. El filtro es el de la lectura 2, completo en `reglas/lectura.nft`:

```text
table inet filtro {
    chain forward {
        type filter hook forward priority filter; policy drop;
        ct state established,related accept                                 # 1
        ct state invalid drop                                               # 2
        iifname "dentro" oifname "fuera" tcp dport 443 accept               # 3
        iifname "fuera" ip daddr 192.168.30.80 tcp dport 443 accept         # 4
    }
}
```

**Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: uno o dos paquetes en un archivo y una corrida de `filtro.py pasar`, qué esperás que dé y, si lo corriste, qué dio. Para las correctas, escribí qué la sostiene.

> **Notas para mantener el router**
>
> 1. Si la caja y la tableta usan el mismo puerto de origen contra el mismo puerto del mismo servidor, el router cambia uno. Por eso el puerto que se ve afuera no alcanza para saber qué equipo fue.
> 2. La regla 4 tiene mal la dirección: lo que llega de afuera dice `203.0.113.5`, así que ahí tiene que ir esa.
> 3. Para que llegue el aviso *Packet Too Big* de una descarga por IPv6 hace falta una regla en `input`, igual que para los mensajes de vecinos.
> 4. La tabla es `inet`. Por IPv6, la caja puede abrir TCP 443 afuera con la regla 3, pero nadie de afuera abre el catálogo. Para abrir solo ese equipo hay que sumar otra regla, con su dirección de IPv6.
> 5. Un paquete que llegue por el cable de afuera escrito a `192.168.30.20:5432` no lo frena la traducción. Acá lo frena la política.
> 6. Que la caja abra el catálogo no prueba la regla 4, porque esos paquetes no cruzan el router.
> 7. La regla 2 no se puede sacar: sin ella, un `SYN-ACK` que nadie pidió le llegaría a la caja.
> 8. Si se agrega, justo después de la regla 1, una que descarta todo lo de la tableta, las conexiones que la tableta ya tenía abiertas siguen andando.
> 9. Este archivo no filtra lo que va dirigido al propio router. Hay que sumar una cadena `input`: la política `drop` de `forward` no lo alcanza.

La próxima persona va a trabajar con estas notas: lo que no corrijas, lo va a creer.

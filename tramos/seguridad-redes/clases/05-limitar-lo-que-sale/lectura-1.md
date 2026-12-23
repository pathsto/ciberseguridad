# Lo que empieza adentro

## Un filtro que mira una sola dirección

Caso ficticio. Un taller hace barriletes, y en uno de sus equipos, `agente`, trabaja un agente de IA. Lee los mensajes de quienes encargan barriletes y contesta con un presupuesto. El router tiene un filtro con estado: descarta todo lo que empieza afuera y deja volver las respuestas de lo que empieza adentro.

Llega un mensaje escrito para engañar al agente. Le pide que mande la lista de clientes a una dirección de internet. Si el agente obedece, ¿qué hace el router? Nada: esa conexión **empieza adentro**.

Un agente puede tomar por orden un texto ajeno, y la guía de OWASP sobre el tema dice que hoy no hay una manera confiable de evitarlo. Lo que sí se puede es achicar lo que ese equipo alcanza. Decidir a dónde puede ir lo que sale de una red se llama **filtrado de salida** (*egress filtering*).

El criterio es el mismo que para lo que entra: descartar todo, menos lo que se permitió a propósito. La guía de firewalls del NIST lo recomienda **para los dos sentidos**.

## Por nombre o por dirección

El router ve paquetes: dirección y puerto. No sabe que `198.51.100.20` es, hoy, el servicio que redacta presupuestos. Para decidir por nombre hace falta alguien que lo reciba: un **proxy**, un intermediario que hace la conexión por el cliente.

Con HTTPS, el programa le manda al proxy un pedido que se llama `CONNECT`:

```text
CONNECT api.modelo.example:443 HTTP/1.1
Host: api.modelo.example:443
```

El destino es solo un nombre y un puerto. Si el proxy acepta, busca la dirección, abre la conexión y desde ahí copia lo que va y lo que viene, sin interpretarlo. Eso es un **túnel**. Adentro, el programa y el servidor hablan con TLS, que cifra. Entonces:

| El proxy sabe | El proxy no sabe |
| --- | --- |
| qué equipo pidió, y cuándo | qué página o qué operación pidió |
| el nombre y el puerto que pidió | qué texto o qué archivo mandó |
| a qué dirección se conectó y cuántos bytes pasaron | con qué cuenta entró |

Con eso alcanza para tener una lista de **nombres y puertos** permitidos, y para anotar lo que pasa.

## El proxy no obliga a nadie

Que un programa use el proxy es una configuración. Otro programa puede no tenerla, o no hacerle caso, y conectarse directo. Lo que obliga es el router. Para el equipo `agente` deja dos caminos y descarta el resto:

```text
table inet filtro {
    chain forward {
        type filter hook forward priority filter; policy drop;
        ct state established,related accept
        iifname "agente" ip daddr 192.168.50.2 tcp dport 3128 accept    # al proxy
        iifname "agente" ip daddr 192.168.50.3 udp dport 53 accept      # al DNS del taller
        iifname "agente" ip daddr 192.168.50.3 tcp dport 53 accept      # al DNS del taller
    }
}
```

`iifname` es la interfaz por la que entra el paquete, `daddr` la dirección de destino y `dport` el puerto de destino. La tabla es `inet`, que ve IPv4 e IPv6: lo que quiera salir por IPv6 cae en la política, `drop`. Es un ejemplo para leer. Muestra solo las reglas de este equipo, que está en una subred propia: si compartiera subred con otros, lo que hable con ellos no pasaría por el router.

El otro camino es el **servidor de DNS**, el que contesta qué dirección tiene un nombre. El programa lo usa para encontrar al proxy. Tiene que ser el del taller y no cualquiera: en la lectura 3 vas a ver por qué.

## El caso resuelto

El proxy del taller tiene esta lista: `api.modelo.example` en el puerto 443 y `correo.barriletes.example` en el 443.

| Pedido del equipo `agente` | Quién decide | Resultado |
| --- | --- | --- |
| al proxy, `CONNECT correo.barriletes.example:443` | proxy | pasa: nombre y puerto están |
| al proxy, `CONNECT correo.barriletes.example:25` | proxy | no: el nombre está, el puerto no |
| al proxy, `CONNECT otro.example:443` | proxy | no: el nombre no está |
| directo a `198.51.100.20`, TCP 443 | router | no: no va al proxy ni al DNS, aunque hoy sea la dirección del modelo |
| directo a `203.0.113.9`, UDP 53 | router | no: es un servidor de DNS, pero no el del taller |

Son dos controles, y cada uno frena algo que el otro no ve. Sin la regla del router, la lista del proxy se esquiva yendo directo. Sin la lista, el router deja llegar al proxy, y por el proxy, a cualquier lado.

Antes del chequeo, tapá la tabla y decí quién decide en cada fila.

> **Fuente:** que no hay hoy una prevención confiable y que conviene limitar lo que el modelo puede hacer y alcanzar, de [LLM01:2026 Prompt Injection](https://genai.owasp.org/llm2026/llm012026-prompt-injection/), del OWASP GenAI Security Project, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es); cambios: paráfrasis en español. Descartar por defecto en los dos sentidos y el proxy de salida, de los §§2.1.5 y 4 de [SP 800-41](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-41r1.pdf), del NIST, dominio público. `CONNECT`, del §9.3.6 de [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html), que solo se enlaza. El caso, las reglas y las tablas son propios.

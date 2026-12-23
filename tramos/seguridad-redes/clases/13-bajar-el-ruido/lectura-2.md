# Cuatro maneras de avisar menos (8 min)

Ajustar una regla (*tuning*) es cambiarla, o cambiar cuándo avisa, para que la cola sirva más. La guía del NIST avisa que, en general, bajar un tipo de error sube el otro. Los cuatro cambios de esta clase solo quitan avisos: ninguno puede descubrir un problema que la regla ya no veía.

## Un caso resuelto

**Caso ficticio.** Una mañana en el taller de trineos, con la regla del puerto 8080. `monitor` revisa la caldera cada hora y tiene permiso. Nadie más debería abrir esa consola.

| n | hora | equipo | destino | caso |
| --- | --- | --- | --- | --- |
| 1 | 08:00 | `monitor` | caldera:8080 | |
| 2 | 08:20 | `oficina` | menu:8080 | |
| 3 | 08:45 | `oficina` | caldera:8080 | X1 |
| 4 | 09:00 | `monitor` | caldera:8080 | |
| 5 | 09:05 | `pintura` | menu:8080 | |
| 6 | 10:00 | `monitor` | caldera:8080 | |
| 7 | 10:10 | `pintura` | caldera:8080 | X2 |
| 8 | 10:12 | `pintura` | caldera:8080 | X2 |

Hay un tercer problema, X3, que se supo por el registro de la caldera: alguien entró por el puerto 8443, y la regla no mira ese puerto.

| Cambio | Qué se calla | Útiles | Inútiles | Perdidos |
| --- | --- | --- | --- | --- |
| Ninguno | | 3 | 5 | 1: X3 |
| **Más precisa:** solo si el destino es `caldera` | 2 y 5 | 3 | 3 | 1: X3 |
| **Un aviso por equipo y por hora** | 3 y 8 | 1 | 5 | 2: X1 y X3 |
| **Exceptuar a** `monitor` | ____ | ____ | ____ | ____ |
| **Apagarla** | todo | 0 | 0 | 3 |

Completá la fila que falta antes de seguir. La vas a usar en el chequeo.

El límite se cuenta así: después de un aviso, ese equipo queda callado 60 minutos; a los 60 justos ya puede avisar de nuevo. A `oficina` le salió el 2, que era ruido, y por eso se calló el 3, que era X1. **El límite mira el equipo y la hora, no el contenido:** deja pasar el primero, y el primero puede ser el que no importa. En cambio, el 8 repetía el problema del 7: se perdió un aviso, no un caso.

## Qué quita cada uno

- **Más precisa** saca avisos en que la regla se equivocó. No toca lo permitido. Y tiene un costo: cuanto más específico es lo que se busca, más fácil es que un cambio lo deje afuera. Si mañana la caldera pasa a otro servidor, la regla deja de verla.
- **Limitar** saca repeticiones. Con ruido espaciado, como el de `monitor`, no saca nada.
- **Exceptuar** saca lo permitido, y también todo lo demás que haga ese equipo.
- **Apagar** saca todo. Sirve cuando nadie va a hacer nada con ese aviso o cuando otra cosa ya mira lo mismo.

## Cómo se escriben en Suricata

Suricata es un IDS libre. Los cambios que no tocan la regla van en un archivo aparte, `threshold.config`. Estas líneas son para leerlas; en esta clase no se ejecutan:

```text
threshold gen_id 1, sig_id 1000020, type limit, track by_src, count 1, seconds 3600
suppress gen_id 1, sig_id 1000020, track by_src, ip 10.7.1.5
suppress gen_id 1, sig_id 1000020
```

- `sig_id` es el número de la regla, y `gen_id`, el grupo del que viene. Normalmente es 1.
- La primera limita: `type limit`, a lo sumo `count` avisos cada `seconds` segundos, contados por dirección de origen (`track by_src`).
- La segunda (*suppress*, callar) exceptúa una dirección. No tiene dónde decir «solo para este destino»: calla la regla para todo lo que haga `10.7.1.5`.
- La tercera no nombra a nadie, así que la regla no avisa nunca.

Para hacerla más precisa, en cambio, se edita la regla.

> **Solo consulta:** Suricata 7.0.10, [Thresholding Keywords](https://docs.suricata.io/en/suricata-7.0.10/rules/thresholding.html) y [Global-Thresholds](https://docs.suricata.io/en/suricata-7.0.10/configuration/global-thresholds.html); [NIST SP 800-94](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-94.pdf), §§2.2 y 3.2.3; y [RFC 9424](https://www.rfc-editor.org/rfc/rfc9424.html#section-5.2.1), §5.2.1, sobre lo específico y lo frágil. Todo en inglés. Paráfrasis; el caso es propio.

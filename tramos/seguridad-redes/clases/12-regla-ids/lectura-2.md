# Probar también lo que no tiene que avisar (8 min)

Una regla puede equivocarse de dos maneras:

- **Falso positivo** (*false positive*): avisa por algo que no era lo que buscabas.
- **Falso negativo** (*false negative*): lo que buscabas pasó y no avisó.

Si solo la probás con el caso que la inspiró, no ves ninguna de las dos. Una regla que avisa con **todo** también acierta ahí. Por eso la tabla de pruebas se escribe **antes** de correr la regla y tiene dos clases de casos: los que tienen que avisar y los parecidos que no.

> **Fuente:** las dos definiciones son una síntesis de [SP 800-94](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-94.pdf), final del §2.2, de Karen Scarfone y Peter Mell, NIST, dominio público en Estados Unidos. Cambios: traducción, resumen y casos propios. La guía habla de actividad maliciosa; acá las usamos para cualquier cosa que la regla busca.

## El mismo texto, en otro lado

**Caso ficticio.** En la pista quedó una página de cuando se instaló el sistema, `/prueba`, que nadie debería usar. La pregunta es si alguien del mostrador se la pide a `turnos` por HTTP sin cifrar.

Lo más fácil es buscar el texto en cualquier parte, en los dos sentidos. Fijate qué pasa cuando se le dice a la regla **dónde** mirar:

| Captura | `content:"/prueba"` | Con `http.uri` antes | Y con `startswith` después |
| --- | --- | --- | --- |
| Pide `/prueba` | avisa | avisa | avisa |
| Pide `/prueba?pista=2` | avisa | avisa | avisa |
| Pide `/ayuda`, y la respuesta dice «Sacar /prueba» | **avisa** | no | no |
| Pide `/fotos/prueba` | **avisa** | **avisa** | no |

- `http.uri` mira solo lo que se pide: la ruta y lo que va después del `?`. No mira la respuesta, ni las cabeceras, ni el cuerpo.
- `startswith` va después de un `content` y exige que el texto esté al **comienzo** de ese lugar.

En negrita están los falsos positivos. La primera regla hubiera parecido perfecta con las dos primeras filas.

> **Solo consulta:** [HTTP Keywords](https://docs.suricata.io/en/suricata-7.0.10/rules/http-keywords.html), §8.12.3, y [Payload Keywords](https://docs.suricata.io/en/suricata-7.0.10/rules/payload-keywords.html), §§8.7.1 y 8.7.4, en inglés. Paráfrasis. Los resultados son de Suricata 7.0.10 con capturas propias.

## Un caso parecido por cada parte

¿Cómo se eligen los casos que no tienen que avisar? Tomá el pedido que sí, y cambiale **una sola cosa**. Si la regla calla, esa parte está haciendo su trabajo. Si cambiás tres cosas a la vez y calla, no sabés cuál la hizo callar.

| Parte de la regla | Caso que la prueba |
| --- | --- |
| La red de origen | El mismo pedido, desde una computadora de la administración |
| El servidor | El mismo pedido, a otro servidor |
| `http.uri` | Otro pedido, con el texto en la respuesta |
| `startswith` | ______ |

Completá la última antes de seguir.

## Lo que va cifrado

Si el mismo pedido viaja por HTTPS, la regla no avisa. No es porque lo haya descartado: **no lo puede leer**. El sensor ve las direcciones, los puertos y el comienzo de TLS, pero no la ruta.

En la tabla de pruebas va como «no avisa», y al lado se anota otra cosa: **esta regla no contesta la pregunta para el tráfico cifrado**. Para eso hace falta mirar donde el pedido ya está descifrado, por ejemplo en el registro del propio servidor.

> **Fuente:** sobre el tráfico cifrado, SP 800-94, §4.3.3.4, con la misma licencia. Cambios: síntesis en español.

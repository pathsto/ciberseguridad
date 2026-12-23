# Una resolución de referencia

Las salidas son del laboratorio, corrido por su `probar.sh` en Ubuntu 24.04 con Python 3.12.3 y cryptography 51.0.1. Si la tuya dice otra cosa, vale la tuya: anotala y buscá la causa.

## 1. Las fechas

**Comunicado.** Pide acelerar el paso a la criptografía poscuántica, empezando por lo más crítico, y volver a evaluar cuánto tiempo más alcanzan los algoritmos actuales. Anuncia un calendario más exigente. No da fechas: dice *will soon release*, «pronto va a publicar».

**Novedades.** El 23 de diciembre de 2026 no había un calendario posterior al IR 8547. Si vos encontraste uno, vale el tuyo.

**IR 8547.**

- Decide quien es dueño de los datos (*data owner*), después de examinar el riesgo.
- No tienen otras fechas. La columna *Parameters* dice «112 bits o más», y ahí entran las cuatro. Que un número sea más grande no lo hace poscuántico.
- Sí: los sistemas federales de mayor valor o impacto, y otros con datos muy sensibles. Para acordar claves, hasta el 31 de diciembre de 2030; para firmar, hasta el 31 de diciembre de 2031.
- AES no aparece en ninguna de las dos. Está más adelante, en la tabla 6, sin fecha para dejarlo.

**CSWP 39.** Hay que proteger la **elección** del algoritmo. Si no, quien ataca influye para que se elija uno débil, aunque los dos lados tengan uno mejor.

## 2. El inventario

| | Decisión | El dato que decide | Fecha y responsable |
| --- | --- | --- | --- |
| A | **Reemplazar ya** X25519. AES-256-GCM se deja anotado | Clave pública anterior a la poscuántica; coordenadas secretas hasta 2045 | Antes de que salga la campaña, en febrero. Ramiro |
| B | **Dejar anotado** | No hay clave pública: la clave está en un papel | — |
| C | **Planificar** | Ed25519 es anterior a la poscuántica y firma datos públicos | Antes de la campaña de 2028. Delfina |
| D | **Dejar anotado** | La clave ya se acuerda con ML-KEM. Aunque no fuera así, los datos se borran a los 30 días | — |
| E | **Planificar** | ECDSA firma, no oculta nada | Febrero, cuando las tablets están en la base. Ramiro |
| F | **Planificar** | ECDH es anterior a la poscuántica, y el secreto termina en abril de 2027 | Después de la campaña, o antes si sale con el cambio de A. Ramiro |
| G | **Dejar anotado** | HMAC no es clave pública | — |
| H | **Dejar anotado** | SHA-256 no es clave pública | — |
| I | **Averiguar** | Las fotos muestran lugares secretos hasta 2045 y no se sabe con qué se cifran | Esta semana. Ramiro. Hasta saberlo, no mandar fotos por ahí |

Tus fechas pueden ser otras. Sirven si dicen de qué dependen y si ninguna espera hasta 2030 sin motivo. En D y en A podés haber separado los dos usos en dos renglones: es mejor.

**Los dos con AES-256** son A y B. En B la clave no viaja y no hay clave pública que romper. En A, quien graba la conexión puede obtener la clave si rompe X25519. El AES es el mismo; cambia cómo llega la clave.

**Lo que no arregla** cambiar A: lo que alguien haya grabado hasta hoy sigue protegido solo con X25519. Conviene anotar qué lugares viajaron así.

**Cuándo volver a mirar** lo anotado: en una fecha fija, por ejemplo cada año, y cuando se publique algo nuevo. G tiene un motivo más: cuando se cambie el equipo, el nuevo no debería usar HMAC-MD5. Dejar anotado no quiere decir «está bien para siempre».

**Los errores más probables:** poner C o E en «reemplazar ya» porque duran mucho. Duran, y por eso conviene planificarlos temprano; pero una firma no guarda un secreto que se pueda abrir después. Y decidir I sin el dato.

## 3. Quién lo dice

| | La fuente… | Palabras que lo muestran |
| --- | --- | --- |
| 1 | **Afirma** qué va a hacer | *will soon release a revised and more aggressive deprecation timeline* |
| 2 | **No lo dice** | Pide anotar, entre otros, *elliptic curves other than P-384 or P-521*. P-256 queda incluida, pero no explica el motivo |
| 3 | **Deduce** | *likely broken or significantly weaker*; antes dice que lee entre líneas: *reading between the lines* |
| 4 | **Recomienda** | *Retire P-256 now*. Dice que la **trata** como rota (*treats P-256 … as broken*): es su política |
| 5 | **Afirma** | *found weaknesses in some of the cryptography that protects the internet*. No publican los métodos, así que nadie de afuera lo puede comprobar con ese texto |
| 6 | **No lo dice** | No nombra ningún algoritmo |

**En el inventario.** OWASP pide retirar P-256 ya (E y F) y desaconseja X25519 y Ed25519 usados solos (A y C). No obliga a nadie por sí misma. El aviso de la NSA pide anotar esos algoritmos, y se dirige a los sistemas de seguridad nacional de Estados Unidos, a su Departamento de Guerra y a las empresas que lo proveen. Al equipo no lo obliga ninguna de las dos. Un buen motivo para adelantar E es que las tablets pasan por la base en febrero: el cambio cuesta poco ese día y mucho después.

**Dos frases para el equipo.** Por ejemplo: «OWASP pide dejar P-256 ya, la NSA pide anotar dónde se usa, y Anthropic y OpenAI dicen que encontraron debilidades en parte de la criptografía de internet, sin decir en cuál». «Ninguna de las fuentes que leímos muestra cómo romper P-256, y ninguna asegura que siga siendo segura.»

## 4. Quien recibe decide

**Como se entrega,** acepta los mensajes 1, 2 y 3 con las dos listas. Con `--solo-2` no cambia nada, porque `recibir` nunca mira `permitidas`. La lista está escrita y nadie la usa.

- 4 no pasa: una firma de Ed25519 no sirve como firma de ML-DSA.
- 5 no pasa por lo mismo, al revés.
- 6 no pasa: `firma_pasa` no conoce la versión 3.

**El paso 1:**

```python
    if ficha["version"] not in permitidas:
        return "version"
```

Con `{1, 2}` siguen entrando 1, 2 y 3. Con `{2}` entra solo el 1; el 2 y el 3 se rechazan por la versión. El 5 y el 6 pueden decir «version» o «firma» según qué mires primero: las dos cosas están mal en ellos.

**El 2 y el 3** no se distinguen. Los dos traen una firma de la versión 1 que pasa, y ese es el problema: si cualquiera puede fabricarla, que pase no separa la ficha verdadera de la falsa. El día que se saca la versión 1 también se rechaza la tablet vieja. Antes hay que actualizarla.

**Si te quedó una marca** en `check.py`:

- «una v2 con la firma en orden, con solo la 1 permitida»: comparaste con un número fijo en lugar de mirar `permitidas`.
- «una v1, con las dos permitidas»: rechazás la 1 siempre, y durante el cambio todavía hace falta.

**Lo que esto no demuestra:** que alguien pueda fabricar firmas Ed25519 hoy. Eso lo supusimos, con la clave de prueba.

## 5. El archivo viejo

Como se entrega, la ficha 4 no pasa en la versión 1 y **pasa en la versión 2**. El programa le puso una firma nueva y válida a un texto que alguien había cambiado. Quien mira solo el archivo nuevo ve cinco fichas en orden.

```python
    if not firma_pasa(ficha, publicas):
        return None
```

**La ficha 4** se aparta y se compara con otra prueba: la libreta de campo, una foto, una copia anterior. En el laboratorio, alguien cambió «capa 5» por «capa 2». La firma no dice cuál es la buena ni si fue a propósito. Si la libreta lo aclara, Delfina puede firmar una ficha nueva con el dato correcto.

**Hasta cuándo sirve:** mientras nadie más pueda fabricar firmas de la versión 1. Después, una ficha falsa pasaría la comprobación y saldría convertida. Haría falta algo que no dependa de esa firma, por ejemplo una lista de hashes de las fichas hecha antes y guardada fuera del alcance de quien las cambie.

**Lo que esto no demuestra:** que las cuatro fichas convertidas digan la verdad sobre el hallazgo. Dicen lo mismo que se firmó.

## 6. La perfumería

**Dictamen:**

1. **Equivocado.** La regla no mira el tamaño. RSA es clave pública anterior a la poscuántica y protege algo que tiene que durar hasta 2040 (A). Es «reemplazar ya».
2. **Equivocado.** Tres viajaron en la versión 1 (D).
3. **Sin sustento.** Ninguna constancia muestra que alguien las haya copiado, y ninguna lo descarta. Se decide como si pudiera haber pasado, porque una copia así no deja rastro en estos registros. Pero no se escribe que pasó.
4. **Equivocado.** La lista del laboratorio se mira cuando el archivo **ya llegó**. La notebook seguiría mandando versión 1 (C): la próxima fórmula viajaría con RSA y recién después se rechazaría. El rechazo avisa; no deshace el viaje.
5. **Correcto.** HMAC-MD5 no es clave pública (G). Con la salvedad de siempre: un equipo nuevo no debería usarlo.
6. **Equivocado.** Las normas del NIST obligan a organismos federales de Estados Unidos, y ninguna ley ni contrato se las exige a la perfumería. Los pedidos igual se planifican: es clave pública anterior a la poscuántica (F). Y OWASP pide retirar P-256 ya, como recomendación.

**Lo primero** es la notebook del taller: actualizarla o dejar de mandar fórmulas desde ahí hoy mismo. El secreto se pierde en el viaje, así que se arregla en quien manda.

**El orden:** el laboratorio ya entiende la versión 2; se actualiza la notebook; se revisa que no quede otro equipo mandando la 1; se saca el 1 de la lista del laboratorio, con fecha y a nombre de Violeta. Y se anota qué tres fórmulas viajaron con RSA.

**Cómo se comprueba:** desde la notebook se manda un archivo de prueba, sin una fórmula verdadera, y el registro tiene que decir «versión 2». Después se manda uno de prueba en la versión 1 y el laboratorio lo tiene que rechazar por la versión.

**Lo que no se puede saber:** si alguien copió las tres fórmulas, ni qué pasó con las que se mandaron antes del 1 de diciembre, que las constancias no cuentan.

El error más tentador es el 4. En las fichas, cerrar la versión 1 en quien recibe alcanzaba para frenar una falsa. Acá lo que se protege es un secreto, y quien recibe llega tarde.

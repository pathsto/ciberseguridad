**`envios.py` es optativo y va después de la parte 2:** muestra cómo se armó cada envío.

Una cinemateca manda películas cifradas y órdenes firmadas a las salas de unos pueblos. Decidís con qué claves se cifra, qué envíos se proyectan, corregís el programa que lo decide y leés qué dicen los certificados de los proyectores.

<!-- con-niveles
**Alcanza con las clases esenciales.** La 10 ayuda, pero es para profundizar: no hace falta.
-->

- **Ayuda permitida: documentación.** Valen las lecturas de las clases y el manual de [openssl verify](https://docs.openssl.org/3.0/man1/openssl-verification-options/), en inglés. El asistente es optativo y entra recién cuando terminaste.
- **Dónde se hace.** En tu computadora, con Python 3.9 o posterior. No se instala nada más: las comprobaciones con la biblioteca y con OpenSSL ya están hechas, y trabajás con lo que dieron. Si no podés correr Python, seguí el programa en papel y anotá «leído» en lugar de «ejecutado».
- **A tu ritmo.** Podés cortar al terminar cualquier parte y no hay límite de intentos.

## El caso

Caso ficticio. La cinemateca cifra cada copia con la clave pública de la sala. Aparte firma una **orden**, que dice qué sala la proyecta, entre qué días, y el SHA-256 de la copia cifrada. En cada sala, un agente recibe los envíos y proyecta solo los que cumplen las reglas. Los envíos pasan por la red de un proveedor, que puede copiarlos, cambiarlos y mandar otros.

Sos responsable de la **sala 3**. Hoy es el 7 de agosto de 2027.

## Los archivos

- [`salidas.txt`](salidas.txt): lo que dio cada comprobación. La parte A es de los envíos; la B, de los certificados.
- [`llegadas.json`](llegadas.json): los mismos envíos de la parte A, para el programa.
- [`decidir.py`](decidir.py): el programa de la sala.
- [`envios.py`](envios.py), **optativo**: arma envíos iguales con la biblioteca `cryptography`, versión 48.0.1 o posterior. Sirve para ver de dónde sale cada dato. Dejalo para después de la parte 2: muestra cómo se armó cada envío.

Bajá los tres primeros a una misma carpeta nueva, desde acá o desde «Archivos de trabajo», más arriba. Abrí ahí la terminal y corré `python3 decidir.py`. En Windows, `py decidir.py`. Tiene que mostrar doce renglones, de la A a la L.

## Qué hay que hacer

**1. ¿Para quién se cifra?** La cinemateca pidió a tres salas su clave pública, para cifrarles copias. Las tres claves llegaron por correo. Para cada una se calculó la huella, el SHA-256 de la clave que llegó, y se buscó otra fuente:

- **sala-3.** La cinemateca llamó al número del contrato firmado el año pasado. Atendió la encargada, a quien conoce, y leyó la huella entera.
- **sala-5.** La huella estaba escrita en el mismo correo que trajo la clave.
- **sala-8.** La cinemateca llamó al número del contrato. Quien atendió, también conocido, leyó la huella entera.

```text
sala-3
  de la clave que llegó   fa890bef f0331632 65e42d75 011d5cd4 3014c514 66b3e403 8f1f67b8 4e5e8ff5
  de la otra fuente       fa890bef f0331632 65e42d75 011d5cd4 3014c514 66b3e403 8f1f67b8 4e5e8ff5

sala-5
  de la clave que llegó   98094f11 7a9e61e1 be4360fb 2a273228 ab2a5503 3e5bb391 d097fcf4 11020853
  de la otra fuente       98094f11 7a9e61e1 be4360fb 2a273228 ab2a5503 3e5bb391 d097fcf4 11020853

sala-8
  de la clave que llegó   25512eb1 a1a10f29 7c406841 5c8c2e1e 590e67ec c882c8ad 9b8eb265 3665d9fe
  de la otra fuente       25512343 4eaacbfb e0dee584 84e10e2e 3a415757 fd298d56 09b94828 9303d9fe
```

Los espacios son para leer mejor. Para cada sala decidí si se cifra con la clave que llegó, y con qué dato. Si no, qué hacés. Después contestá: una persona de la oficina cifró igual una copia con la clave que llegó de la sala 8, y el programa no dio ningún error. ¿Qué muestra eso? ¿Quién puede abrirla?

**2. ¿Qué se proyecta?** La sala acepta las órdenes con esta lista, que cargó en persona alguien de la cinemateca:

| Clave | Estado | Uso |
| --- | --- | --- |
| `programacion-1` | retirada | proyectar |
| `programacion-2` | vigente | proyectar |
| `tecnica-1` | vigente | sonido |

Un envío se proyecta si cumple las seis reglas:

1. La clave que dice usar está en la lista, vigente y para el uso `proyectar`. Si no, `"clave"`.
2. La firma pasa **con esa clave**, la que está en la lista. Si no, `"firma"`.
3. La orden es para esta sala. Si no, `"sala"`.
4. Hoy está entre `desde` y `hasta`, los dos días incluidos. Si no, `"fecha"`.
5. La copia que llegó tiene el SHA-256 que dice la orden, y abre con la clave de la sala. Si no, `"copia"`.
6. Ese número de orden no se proyectó ya. Si no, `"repetida"`. **Un envío rechazado no gasta su número.**

Los doce envíos de la parte A de `salidas.txt` llegaron hoy, en ese orden. Antes, la sala no había proyectado ninguno de esos números. Para cada uno escribí si se proyecta o el motivo del rechazo, y el dato que lo decide. Si rompe más de una regla, alcanza con uno de sus motivos. **Decidí con las reglas, sin mirar qué dice el programa.**

Después explicá tres rechazos:

- **C:** la firma pasa con la clave que vino adjunta. ¿Por qué no alcanza?
- **E:** la firma pasa y la copia abre. ¿Qué pudo haber pasado?
- **H:** la orden es buena y la copia es la que dice la orden. ¿Quién tiene que arreglarlo, y cómo?

**3. El programa corregido.** `decidir.py` no cumple las seis reglas: tiene más de una falla. Decí cuáles son y qué permite cada una. Corregilo, con el mismo nombre y lo que recibe. Tiene que servir para cualquier envío y cualquier lista, no solo para estos doce. Si un envío rompe más de una regla, puede devolver cualquiera de sus motivos. Correlo con las doce llegadas y compará con tu parte 2.

**4. Los certificados.** Cada proyector tiene un certificado. Con su clave firma el **parte** del mes, que dice qué pasó y cuándo, y la cinemateca lo comprueba antes de pagar derechos. La cinemateca confía en su raíz, y de ella salen dos intermedias, `interior` y `litoral`. En la parte B de `salidas.txt` hay seis comprobaciones, hechas con los archivos que había a mano.

Con cada una decidí: **se acepta** el certificado, **se rechaza** o **todavía no se sabe**. Escribí qué lo muestra y qué hacés después.

Por último: `proy-04.crt` dio `OK`. Escribí dos cosas que ese `OK` no dice sobre un parte que llega a nombre de ese proyector.

## Qué entregás

Un solo texto con las cuatro partes. En la 3, las fallas, la función `decidir` corregida y lo que dio con las doce llegadas.

## Comprobá tu trabajo

Usá «Compará tu solución», más abajo en esta página. Alcanza sola, sin asistente: trae las decisiones, un programa que cumple y más envíos para probar el tuyo.

1. **Abrila cuando tengas tu trabajo terminado:** contiene la solución. Si querés que un asistente lo revise, hacelo antes.
2. **Compará una parte por vez.** Va en el mismo orden que la consigna y dice qué hace falta para que cada objetivo quede en **«logrado»**.
3. **Buscá en tu trabajo el dato que lo muestra** y comprobalo:
   - **Una sala:** preguntate quién pudo escribir las dos huellas.
   - **Un envío:** buscá en `salidas.txt` el renglón que lo decide.
   - **Tu programa:** corré los envíos, o seguilos en papel si no podés correr Python.
   - **Un certificado:** buscá el renglón de la salida en que te apoyás.
4. **Si uno queda en «todavía no»,** corregí esa parte y volvé a comparar. No se promedia.

Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y comprobaste un caso concreto de cada uno. Lo decidís vos.

### Si querés una revisión de tu asistente

Es optativa. Te da pistas, y no decide si lo lograste ni aprueba el tramo. El texto para copiar está en «Pedile una revisión a tu asistente». Usalo con tu trabajo terminado, porque trae los resultados adentro, y antes de abrir la solución. Sirve uno gratuito.

- **Cuando te pida el trabajo,** pegá las cuatro partes en un solo mensaje.
- **Por cada objetivo contesta** «logrado» o «todavía no», con un caso concreto. Si falta algo, te da una pista y no la solución. Corregí y volvé a pegar tu trabajo entero.

**Puede equivocarse**, también cuando suena seguro: puede leer mal un envío, o decir que corrió algo que no corrió. No le creas sin mirar:

- **Si dice que decidiste mal un envío,** pedile el dato y buscalo en `salidas.txt`.
- **Si dice que tu programa falla,** pedile el envío, la lista y el día. Agregalo a `llegadas.json` y correlo.
- **Si discute un certificado,** pedile el renglón de la salida en que se apoya.
- **Si dice «logrado»,** comprobá vos un caso, como en el paso 3 de arriba.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te da la solución o sigue confundido, empezá un chat nuevo o seguí sin él.

## Si te trabás

- **No sabés si una huella sirve.** Preguntate quién podría haber escrito las dos. Volvé a la [lectura 3 de la clase 9](../../clases/09-acordar-un-secreto/lectura-3.md).
- **Una copia abre y no sabés si alcanza.** Cualquiera que tenga la clave pública puede cifrar. Volvé a la [lectura 2 de la clase 10](../../clases/10-cifrar-para-el-destinatario/lectura-2.md).
- **Una firma pasa y dudás.** Fijate con cuál clave pasa, y para qué uso está esa clave. Volvé a la [lectura 2 de la clase 11](../../clases/11-firmas/lectura-2.md).
- **Un envío te da distinto que el programa.** Tomá las seis reglas en orden y anotá sí o no en cada una. El programa puede estar mal: es la parte 3.
- **No entendés un error de OpenSSL.** Fijate en `at N depth`: 0 es el proyector, 1 es quien le firmó. Volvé a la [lectura 2 de la clase 12](../../clases/12-certificados/lectura-2.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí «Compará tu solución» y leé solo la parte en la que te trabaste.

> **Fuente:** el caso, los programas y los envíos son propios. `salidas.txt` guarda corridas del 23 de diciembre de 2026, con claves inventadas. Las tres huellas son números al azar. Qué comprueba cada opción de `openssl verify`, de su [manual](https://docs.openssl.org/3.0/man1/openssl-verification-options/), en inglés. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.

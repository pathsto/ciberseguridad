# Desafío 2 · Reconstruir qué pasó con registros de varios lugares y decir qué no se sabe

Cubre las clases 6 a 10 y se resuelve con lo visto hasta la 10.

**Alcanza con las clases esenciales.** La 7 y la 10 ayudan, pero son para profundizar: no hacen falta.

En una estación que mide un glaciar, alguien leyó cientos de fotos una noche y después salió algo grande a internet. Con registros de seis lugares, y uno con la hora mal, armás la línea de tiempo, decidís qué está probado y limitás el acceso que quedó abierto. Validás tu trabajo con un agente o con la solución para comparar. No hace falta esperar a nadie.

- **Ayuda permitida: documentación.** Valen las lecturas de las clases y el manual [sshd(8)](https://manpages.debian.org/trixie/openssh-server/sshd.8.en.html), en inglés, en la parte «AUTHORIZED_KEYS FILE FORMAT». El asistente entra recién para validar.
- **Dónde se hace.** En papel o en un archivo de texto, leyendo registros guardados. No necesitás una máquina virtual.
- **Cuánto lleva.** Entre dos horas y media y tres horas. Es una estimación: todavía no la medimos. Podés cortar al terminar cualquier parte y no hay límite de intentos.
- **No bloquea nada.** Podés seguir con la clase 11 o con el proyecto aunque no lo hayas terminado.

## El caso

Caso ficticio. Una estación de montaña mide cuánto se mueve un glaciar. Está tres horas detrás de UTC. Hoy es lunes 14 de junio de 2027 y alguien revisa la noche del martes 8 al miércoles 9.

```text
 base 10.92.1.0/24              router r1                     internet
   gabinete   10.92.1.12  ----- |  sale con la dirección  |
   otros, por DHCP              |  198.51.100.20          |---- internet
                                |                         |
 servidores 10.92.2.0/24        |  túnel 10.92.9.0/24     |
   puente     10.92.2.5   ----- |    elsa   10.92.9.2     |
   mediciones 10.92.2.10        |    dario  10.92.9.3     |
   fotos      10.92.2.11        +-------------------------+
```

- `puente` es un servidor de SSH. `mediciones` muestra los datos en TCP 8443. `fotos` guarda las fotos en TCP 445. Los tres están en la misma subred.
- `fotos` deja leer con la cuenta `lectura`, sin contraseña, a cualquier equipo de la subred `servidores`.
- El filtro de `r1` deja que `elsa` llegue por el túnel solo a `mediciones`, TCP 8443, y `dario`, solo a `puente`, TCP 22.
- **`dario`** mantiene los sensores del glaciar. Entra por SSH a la cuenta `visitas` de `puente` y, con una redirección de puertos, mira `mediciones`, TCP 8443. No necesita nada más.
- **`nora`** administra `puente` desde `gabinete`, con la misma cuenta y su propia clave. Necesita una terminal.

Hay dos sensores en `r1`, los dos con la hora de `r1`:

- **`dentro`** ve lo que cruza `r1`, antes de que cambie las direcciones para salir a internet.
- **`afuera`** ve lo que sale y entra por el cable de internet, después de ese cambio.

[`registros.txt`](registros.txt) tiene nueve secciones, con un identificador en cada renglón: el túnel (T), las conexiones que vio `dentro` (F) y su estado (G), las que vio `afuera` (A), las consultas de nombres (N), los préstamos de DHCP (P), lo que anotó SSH en `puente` (S), lo que anotó `fotos` (H) y las claves que acepta `puente` (K). **Leé los encabezados:** dicen en qué hora está cada sección y qué falta.

## Qué hay que hacer

**1. Las horas.**

- El reloj de `fotos` no anda bien. Calculá cuánto hay que sumarle para tener UTC, con dos pares de renglones que muestren el mismo hecho en `fotos` y en otro registro.
- Pasá a UTC la conexión que recibió `fotos` desde `puente`, la primera lectura y la última.
- Decí qué equipo tenía prestada `10.92.1.63` a las 01:33:01 UTC, y la cuenta que hiciste.

**2. La línea de tiempo.** Los pasos en orden, en UTC, cada uno con el identificador que lo sostiene. Tienen que estar, por lo menos: la sesión de SSH con la clave `dario`, la conexión de `puente` a `fotos`, la primera y la última lectura, el momento en que `dentro` se detuvo y el momento en que volvió, la consulta de `10.92.1.63` y la subida grande a internet.

**3. Once afirmaciones.** Alguien las escribió en un informe. Poné cada una en una categoría:

- **probada:** un registro muestra todo lo que dice;
- **refutada:** un registro la contradice;
- **no alcanza:** ningún registro la muestra entera y ninguno la contradice. Puede ser cierta.

Para las dos primeras, citá el renglón. Para la tercera, escribí qué dato falta.

1. «A las 01:03 UTC se abrió en `puente` una sesión de SSH con la clave `dario`.»
2. «Quien abrió esa sesión fue Dario en persona.»
3. «`fotos` empezó a entregar los 412 archivos antes de que se abriera esa sesión.»
4. «Las 412 fotos salieron de la estación por esa sesión.»
5. «Esa noche `puente` no se conectó con `fotos`: el sensor `dentro` no lo vio.»
6. «Cuando `10.92.1.63` preguntó por `deposito.nubeblanca.example`, la dirección estaba prestada a `impresora`.»
7. «Antes de la consulta de las 01:33:01, otro equipo de la estación ya había recibido la dirección `203.0.113.97`.»
8. «Entre las 01:33 y las 01:37 UTC se subieron más de 90 MB desde la estación a `203.0.113.97`.»
9. «Esa subida la hizo `estacion-meteo`.»
10. «En esa subida iban las fotos.»
11. «A las 00:58 UTC, el sitio que abrió `gabinete` fue `puerta.nubes.example`.»

**4. Lo que no se vio, y qué se cuenta.**

- Por qué `dentro` no muestra la conexión entre `puente` y `fotos`, qué otro rato no vio y qué dato no puede dar nunca `afuera`.
- Un párrafo de entre cinco y ocho oraciones para quien coordina la estación: qué está probado, qué no se sabe y qué harías primero. Lo primero se tiene que poder deshacer y no puede borrar registros.

**5. El acceso.**

- La línea K2 corregida: con esa clave, `dario` tiene que poder redirigir solo a `mediciones`, TCP 8443, y no ejecutar nada. La clave puede ir cortada, como en el archivo.
- Dos pruebas con esa clave: una que tiene que andar y una que tiene que fallar.
- Por qué una regla más en `r1` no alcanza para frenar lo que hizo `puente`.
- Un registro que sumarías para poder decidir la afirmación 4 o la 9: qué guarda, cuántos días, quién lo lee y qué datos de más **no** junta.

## Qué tenés que lograr

1. **Las horas están bien.** La corrección sale de dos pares y la línea de tiempo está en orden (partes 1 y 2).
2. **Cada afirmación está en su lugar,** con el renglón que la decide o el dato que falta (parte 3).
3. **Sabés qué no se vio y no afirmás de más** (parte 4).
4. **El acceso queda limitado** a lo que `dario` necesita, y el registro nuevo contesta una pregunta concreta (parte 5).

## Qué entregás

Un solo texto con las cinco partes.

## Validá tu trabajo

### Con un agente

1. Abrí [`validador.md`](validador.md) y copiá el texto entero. En GitHub, usá el botón *Copy raw file*. **Hacelo cuando tengas tu trabajo terminado:** adentro están los resultados.
2. Pegalo en el asistente que uses. Sirve uno gratuito. Cuando te pida el trabajo, pegá tus cinco partes, sin datos personales.
3. Por cada objetivo contesta **«logrado»** o **«todavía no»**, con un dato concreto. Si falta algo, te da una pista y no la solución. Corregí y volvé a pegar tu trabajo entero.

**El agente puede equivocarse**, también cuando suena seguro: puede hacer mal una resta, dar por probado algo que solo es probable o aprobar de más. No le creas sin mirar:

- **Si discute una hora,** pedile los dos renglones y hacé la cuenta vos.
- **Si discute una categoría,** pedile el renglón que prueba o que contradice la frase, entera. Buscalo en `registros.txt`. Si no hay ninguno, va en «no alcanza».
- **Si dice que tu línea de SSH no sirve,** pedile qué opción lo hace fallar y buscala en el manual.
- **Si dice «logrado» en la parte 4,** pedile la frase tuya que dice qué no se sabe.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te da la solución o sigue confundido, empezá un chat nuevo o validate sin agente.

### Sin un agente

Usá [`comparar.md`](comparar.md). Trae las horas, la línea de tiempo, las once afirmaciones con su motivo y cómo decidir el resto. Alcanza para cerrar el desafío. Abrilo cuando tengas tu trabajo terminado.

## Cuándo está cumplido

Lo decidís vos. Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y tenés, para cada uno, el dato concreto que lo muestra y que comprobaste. No se promedia: si uno queda en «todavía no», corregí y volvé a validar.

## Si te trabás

- **No encontrás dos renglones del mismo hecho.** Buscá en `fotos` una dirección y un puerto que también estén en F. Volvé a la [lectura 3 de la clase 7](../../clases/07-donde-poner-un-sensor/lectura-3.md).
- **La lectura de las fotos te da antes que la sesión de `dario`.** Revisá si corregiste solo la zona horaria. También hay minutos.
- **No sabés de quién era `10.92.1.63`.** Pasá los préstamos a UTC. Volvé a la [lectura 2 de la clase 9](../../clases/09-consultas-de-nombres/lectura-2.md).
- **Dudás entre «probada» y «no alcanza».** Buscá la palabra de la frase que ningún renglón muestra. Volvé a la [lectura 1 de la clase 10](../../clases/10-trafico-cifrado/lectura-1.md).
- **La línea de SSH te da vueltas.** Mirá qué hace y qué no hace cada opción en la [lectura 3 de la clase 6](../../clases/06-acceso-remoto/lectura-3.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí `comparar.md` y leé solo la primera parte.

> **Fuente:** el caso y los registros son propios. Que ECH cifra el nombre del sitio y solo deja saber a qué proveedor se conecta alguien, del §1 del [RFC 9849](https://www.rfc-editor.org/rfc/rfc9849.html#section-1), en inglés; solo se enlaza. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.

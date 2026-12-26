# La carpeta y la hoja de custodia

Esta práctica suma 105 minutos en cuatro partes. Podés cortar al terminar cualquiera: «Para retomar» dice qué guardar.

**Ayuda permitida: documentación** en las partes 1 y 2: los textos enlazados, el README del laboratorio, la ayuda de los comandos y un diccionario. En las partes 3 y 4, **sin ayuda**: solo tus notas, las lecturas y lo que muestra la consigna. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia.

Todo el caso es ficticio, también los archivos. No uses archivos de tu trabajo ni de otra persona. Nada de esto es asesoramiento legal.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README. **Si no podés usar una terminal**, hacé la parte 2 leyendo las salidas del final y anotá «leído», no «ejecutado». El resto se hace en papel.

## El caso

**Caso ficticio.** En una academia de idiomas trabajan 22 personas. Un agente, `agente-consultas`, contesta correos y deja propuestas las devoluciones de dinero. Una persona de Administración las aprueba en la plataforma, que es el sistema de inscripciones y pagos.

El miércoles 9 de diciembre de 2026 una estudiante, Abril, pidió que le devolvieran una clase que no se dio. Le correspondían 48. Se le pagaron 480.

La directora, Elvira, le encargó por escrito a Darío, de Soporte, que junte lo necesario para explicarlo. El viernes 11 hay cinco archivos:

| Archivo | Qué es |
| --- | --- |
| `agente.log` | Lo que anotó el agente sobre la devolución D-207, en UTC |
| `correo-1.eml` | El pedido de Abril |
| `correo-2.eml` | La respuesta del agente |
| `captura.png` | Una captura de la pantalla de D-207, ya aprobada |
| `cuotas.csv` | La planilla que leyó el agente, con el valor de cada curso |

## 1. Leer las dos fuentes (30 min)

Las dos están en inglés.

**El [RFC 3227](https://www.rfc-editor.org/rfc/rfc3227).** Leé la sección 2 completa y la 4. Es de 2002: los ejemplos de equipos son viejos y los principios sirven.

1. ¿Qué dos cosas pide anotar sobre la hora?
2. En §2.3, ¿quién no tendría que ver la información que se junta de paso?
3. En §4.1, ¿cuáles de las cuatro cosas de la lista hablan de manos y no del archivo?
4. ¿Qué aconseja §4.2 sobre el acceso?

**La [guía SP 800-86 del NIST](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf).** Leé §3.1.2, en las páginas 3-3 a 3-5 según el número impreso (27 a 29 del archivo). *Message digest* es otro nombre para un hash.

5. ¿Qué tres pasos propone para conseguir los datos?
6. ¿Sobre qué se trabaja: el original o la copia?
7. El último párrafo nombra una preocupación que es la de la lectura 3. ¿Cuál?

**Si una página no abre**, seguí con la parte 2: las lecturas alcanzan. Anotá qué preguntas quedaron sin contestar.

**Para retomar:** guardá las respuestas.

## 2. La copia, el hash y una letra (30 min)

Conseguí el laboratorio: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Sin `git`, en esa página, **Code** y **Download ZIP**; la carpeta se llama entonces `ciberseguridad-main`. Abrí una **terminal**, la ventana donde se escriben comandos. En Windows, abrí PowerShell. Entrá a la carpeta y no te muevas de ahí:

```text
cd ciberseguridad/tramos/riesgo-derecho/labs/11-guardar-evidencia
```

La carpeta `entregado/` tiene los cinco archivos. No los cambies.

**a. Hacer las copias.** `mkdir` crea una carpeta y `cp` copia; en PowerShell, `Copy-Item` copia. Quedan dos: `original`, que no se toca, y `copia`, para trabajar. También se copian dos planillas vacías para la parte 3.

En Linux y macOS:

```sh
mkdir trabajo
cp -Rp entregado trabajo/original
cp -Rp trabajo/original trabajo/copia
cp plantillas/*.csv trabajo/
```

En Windows:

```powershell
mkdir trabajo
Copy-Item entregado trabajo/original -Recurse
Copy-Item trabajo/original trabajo/copia -Recurse
Copy-Item plantillas/*.csv trabajo
```

`-R` y `-Recurse` incluyen todo lo que hay adentro. `-p` conserva la fecha de cada archivo. Si `trabajo` ya existe, cambiale el nombre y empezá de nuevo.

**b. Calcular los hashes del original.** El `>` guarda la salida en un archivo, y `cat` lo muestra.

En Linux:

```sh
(cd trabajo/original && sha256sum *) > trabajo/hashes.txt
cat trabajo/hashes.txt
```

En macOS:

```sh
(cd trabajo/original && shasum -a 256 *) > trabajo/hashes.txt
cat trabajo/hashes.txt
```

En Windows:

```powershell
Get-FileHash trabajo/original/* -Algorithm SHA256 | Format-List Hash, Path
```

Los hashes los escribe con mayúsculas. Es lo mismo: `A` y `a` son la misma cifra.

**c. Comparar la copia.** Escribí qué esperás. `-c` lee la lista, recalcula cada hash y dice si coincide.

En Linux:

```sh
(cd trabajo/copia && sha256sum -c ../hashes.txt)
```

En macOS:

```sh
(cd trabajo/copia && shasum -a 256 -c ../hashes.txt)
```

En Windows se comparan de a uno: `-eq` contesta `True` si son iguales. Repetilo con los otros cuatro nombres.

```powershell
(Get-FileHash trabajo/original/correo-1.eml).Hash -eq (Get-FileHash trabajo/copia/correo-1.eml).Hash
```

**d. Cambiar una letra.** Este comando lee el original y escribe la copia con «Bola» en lugar de «Hola». Antes de comparar, **predecí**: ¿qué va a decir de cada uno de los cinco archivos?, ¿cuántos de los 64 signos del hash van a quedar en su lugar?

En Linux y macOS:

```sh
sed 's/Hola/Bola/' trabajo/original/correo-1.eml > trabajo/copia/correo-1.eml
```

En Windows:

```powershell
(Get-Content trabajo/original/correo-1.eml -Raw).Replace('Hola', 'Bola') | Set-Content trabajo/copia/correo-1.eml -NoNewline
```

Repetí la comparación del punto c. Después mirá los dos hashes de `correo-1.eml`, el de `original` y el de `copia`. En Linux, `sha256sum trabajo/*/correo-1.eml`; en macOS, `shasum -a 256 trabajo/*/correo-1.eml`; en Windows, `Get-FileHash trabajo/*/correo-1.eml | Format-List Hash, Path`.

**e. Restaurar.** Copiá otra vez desde el original y repetí la comparación. Tienen que coincidir los cinco.

En Linux y macOS:

```sh
cp -p trabajo/original/correo-1.eml trabajo/copia/correo-1.eml
```

En Windows:

```powershell
Copy-Item trabajo/original/correo-1.eml trabajo/copia/correo-1.eml
```

**f. Otro nombre.** Predecí si cambia el hash cuando cambia el nombre. Copiá `trabajo/copia/correo-1.eml` como `trabajo/otro-nombre.eml` y calculá el hash de ese archivo.

Si tenés Python 3.9 o posterior, `bash check.sh carpetas` recalcula todo; en Windows, `py comprobar.py carpetas`.

**Para retomar:** guardá la carpeta `trabajo/`, tus predicciones y lo que dio.

## 3. La hoja de custodia (30 min)

Esto contó cada persona. Todo pasó en la sede, donde la hora es UTC−3, salvo que diga otra cosa.

> El viernes 11 de diciembre de 2026, Darío exportó `agente.log` del panel del agente. El panel trabaja en UTC y marcaba las 13:05. Ivana exportó los dos correos de la casilla `consultas`, que es de la academia, a las 10:12. Nora hizo la captura en la plataforma, desde su computadora, a las 10:20. Darío bajó `cuotas.csv` de la carpeta compartida, y el servidor anotó la bajada a las 13:31 UTC.
>
> Ivana le pasó los dos correos a Darío a las 10:40. Nora le pasó la captura a Darío a las 10:45. Los archivos quedaron en una carpeta que abren los tres. A las 10:50, Darío hizo la copia, calculó los cinco hashes y guardó la lista en esa misma carpeta.
>
> A las 11:30, Darío le dio a Elvira un pendrive con los cinco originales y la lista de hashes impresa, para que los guarde bajo llave.
>
> El lunes 14, a las 9:15, Elvira le dio a Bruno otro pendrive, con una copia de los cinco archivos, para que escriba la explicación. Bruno se lo devolvió el martes 15 a las 17:40.

Completá las dos planillas de `trabajo/` con un editor de texto o una planilla de cálculo. También se pueden hacer en papel.

- **`archivos.csv`**, un renglón por archivo: `archivo`, `sha256` entero, `quien_lo_junto`, `de_donde`, `fecha`, `hora` y `huso`.
- **`pases.csv`**, un renglón cada vez que algo cambia de manos: `que_pasa_de_manos`, `fecha`, `hora`, `huso`, `de`, `a` y `para_que`.

La fecha va como `2026-12-11`, la hora como `10:05` y el huso como `UTC-3` o `UTC`. Podés dejar una hora como la da el relato o pasarla a otro huso, si el huso queda bien puesto. En un archivo CSV cada dato va separado por una coma: si un texto lleva coma, escribilo entre comillas. Una planilla de cálculo puede cambiar sola las fechas al guardar: abrí el archivo después y miralo.

Antes de comprobar, anotá cuántos pases contaste. Después corré `bash check.sh`; en Windows, `py comprobar.py`. Sin Python, recalculá cada hash y seguí la cadena con el dedo: cada cosa que alguien entrega la tuvo que haber juntado, copiado o recibido antes.

**Para retomar:** guardá las dos planillas.

## 4. Dos preguntas difíciles (15 min)

Contestá con las horas y los nombres del caso. Cuatro o cinco renglones para cada una.

1. El hecho fue el miércoles 9 y los hashes son del viernes 11. Si hoy coinciden, ¿qué queda mostrado y qué no? Nombrá una cosa concreta que ayudaría a cubrir lo que falta.
2. Darío administra el panel del agente y la carpeta donde están los archivos y la lista de hashes. ¿De qué sirve la lista ahí? ¿Qué cambia con la que tiene Elvira, y desde qué hora?

**Para retomar:** guardá las dos respuestas. Las vas a usar en la entrega.

## Salidas para leer

Salieron de correr estos comandos en macOS 26.4 el 26 de diciembre de 2026. Linux muestra las mismas líneas, salvo la advertencia del final, que cambia de texto.

**Punto b:**

```text
50fb839c72f4d8f1ba71aed28377620684f1ded23e595bc47b8a3b581e0e3db9  agente.log
160cb82085803ddb59968208d3ee7e27f3d6a7016c467b4968dfc22313a6f2c4  captura.png
d59f00c606d7d79a9e7abdc628afc70398466d8d29d797b871487813b16d2a05  correo-1.eml
a5e34554ed7d757e04c40993b1687393e357c0d331c668e4b543abd708e57660  correo-2.eml
f9281077978fe1c65867e6fbb6aa1db872a37f888438634e28e5ca55f93a86e1  cuotas.csv
```

Las de los puntos c, d, e y f están en la solución, porque primero hay que predecirlas.

> **Fuente:** los comandos, de las páginas de [sha256sum](https://www.gnu.org/software/coreutils/manual/html_node/sha2-utilities.html), de GNU Coreutils; [shasum](https://perldoc.perl.org/shasum), de Perl; y [Get-FileHash](https://learn.microsoft.com/es-es/powershell/module/microsoft.powershell.utility/get-filehash), de Microsoft. Solo como enlace. El caso, los archivos y el programa son propios.

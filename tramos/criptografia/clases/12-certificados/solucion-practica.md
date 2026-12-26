# Una resolución de referencia

Las salidas son del laboratorio, corrido por su `probar.sh` en Ubuntu 24.04 con OpenSSL 3.0.13. También se corrió en macOS, con OpenSSL 3.6.4 y 4.1.1, y dio los mismos errores. Si la tuya dice otra cosa, vale la tuya: anotala y buscá la causa.

## 1. La cadena

`subject` es `reloj-07`, `issuer` es `norte`, y dice `CA:FALSE` y `Digital Signature`. La verificación da `OK`: del reloj a `norte`, y de `norte` a la raíz.

**Lo que esto no demuestra:** que alguien haya mirado si el certificado sigue en pie. Tampoco que quien lo muestra tenga su clave privada.

## 2. Las lecturas (optativa)

**§4.2.1.9.**

- No se puede. Si falta el dato, o está y no dice que es una autoridad, esa clave no debe usarse para comprobar certificados.
- No entra. La nota entre paréntesis dice que el último certificado no es un intermedio y no cuenta para el límite. Agrega que suele ser uno final, aunque también puede ser el de una autoridad.

**§3.3.**

- Un cambio de nombre y un cambio en la relación entre el titular y la autoridad, por ejemplo alguien que deja de trabajar en la organización.
- El número de serie.
- Porque está firmada: quien la reparte no puede cambiarla sin que se note.
- Hasta una semana: hasta que toque publicar la lista siguiente. Quien verifica puede tardar más si no la busca.

## 3. Tres cadenas dudosas

| Caso | ¿Pasa? | Por qué |
| --- | --- | --- |
| 1 `reloj-07`, sin `norte` | No, error 20 | La cadena se corta: nadie le dio a la mesa el certificado de quien firmó |
| 2 `reloj-99`, firmado por `reloj-07` | No, errores 79, 25 y 32 | Las firmas están bien; `reloj-07` no podía firmar certificados |
| 3 `reloj-08`, con límites de intermedia | **Sí** | Es el último de la cadena, y `pathlen:0` de `norte` no lo cuenta |
| 4 `reloj-98`, firmado por `reloj-08` | No, error 25 | Ahora `reloj-08` quedó en el medio, y `norte` no admite ninguna autoridad debajo |

`emitir.sh` no pregunta nada: firmó los tres sin quejarse.

**Los tres errores del caso 2**, con su renglón en `limites.cnf`:

- **79, `invalid CA certificate`**, en `reloj-07`: `CA:FALSE`.
- **25, `path length constraint exceeded`**, en `norte`: `pathlen:0`, porque quedó un certificado entre `norte` y el final.
- **32, `key usage does not include certificate signing`**, en `reloj-07`: `keyUsage` dice `digitalSignature` y no `keyCertSign`.

En el caso 4, `reloj-08` tiene los permisos de una autoridad, así que el 79 y el 32 desaparecen. Lo frenó el límite que la raíz le había puesto a `norte`. Es la razón para ponerlo: no evita el error, evita que se extienda.

**El caso 1 y un desconocido** pueden dar el mismo error 20: no se encontró un certificado de quien firmó. Antes de decir que el reloj es falso, pediría los certificados intermedios y probaría de nuevo.

**Lo que esto no demuestra:** que `reloj-99` sea parte de un engaño. El error dice qué límite no se cumplió.

## 4. El robo

La lista no nombra el reloj: trae el número de serie de su certificado, el mismo de la parte 1.

| Mesa | ¿Pasa? | Qué le falta |
| --- | --- | --- |
| 1 No pide, sin lista | **Sí** | Pedir que se miren las listas, y tener una |
| 2 Pide, con la del lunes | **Sí** | Una lista más nueva. La que tiene es verdadera y está vigente |
| 3 Pide, con la nueva | No, error 23 | Nada |
| 4 Pide, sin lista | No, error 3 | La lista. El rechazo no dice nada del reloj |
| 5 No pide, con la nueva | **Sí** | Pedirlo: darle la lista no alcanza |

El reloj robado entra en la 1, la 2 y la 5.

**Ocho días después,** `reloj-08` da error 12, `CRL has expired`, aunque nadie lo revocó. Quien exige una lista vigente depende de que la autoridad publique a tiempo.

**La palabra OK.** La salida dice `OK` y el código es 2. OpenSSL tomó `-crl_check` y lo que sigue como nombres de certificados, no pudo abrirlos y verificó el reloj sin mirar la lista. Un programa que busque `OK` acepta un reloj robado. Uno que mire el código lo rechaza. Las opciones van antes del certificado, y se mira el código.

**El certificado nuevo** pasa: su número de serie no está en la lista, y su clave es otra, que el ladrón no tiene.

**Lo que esto no demuestra:** que cada mesa reciba la lista. Acá se la diste vos.

## 5. El programa (optativa)

Como se entrega, falla en cinco: el revocado, la lista de `norte` que falta, la vencida, la intermedia revocada y la lista de la raíz que falta.

Con el punto 3 quedan **dos** marcas:

```sh
if openssl verify \
    -trusted "$carpeta/raiz.crt" \
    -untrusted "$carpeta/cadena.pem" \
    -crl_check \
    -CRLfile "$carpeta/norte.crl" \
    "$certificado"
```

Con el punto 4, ninguna:

```sh
if openssl verify \
    -trusted "$carpeta/raiz.crt" \
    -untrusted "$carpeta/cadena.pem" \
    -crl_check_all \
    -CRLfile "$carpeta/norte.crl" \
    -CRLfile "$carpeta/raiz.crl" \
    "$certificado"
```

También sirve verificar en dos comandos, primero la intermedia y después el reloj, si se exige que pasen los dos.

**Si te quedó una marca:**

- «un reloj en regla», con error 3: pedís mirar toda la cadena y diste una sola lista.
- «un reloj en regla, cuando la raíz revocó a norte»: dejaste `-crl_check`, que mira solo el final.
- «falta la lista…»: tu programa sigue de largo si el archivo no está. Tiene que rechazar.
- Los dos que había que aceptar, con mensajes sobre archivos que no se encuentran: las opciones quedaron después de `"$certificado"`, o falta una barra `\`.

**Un caso que pasa y sería un problema.** Hay varios: un reloj robado ayer, si la lista es de antes de ayer; un reloj robado que nadie denunció; el certificado de `reloj-07` mostrado por otra persona, que lo copió. Los dos primeros se achican con listas más frecuentes y con un modo fácil de avisar. El tercero lo frena la firma de la planilla: el programa tiene que comprobarla con la clave de ese certificado.

## 6. Los pluviómetros

**Dictamen:**

1. **Equivocado.** Las mira: en la prueba rechazó a `pluvio-31` por la lista del 11 (E), y a los de `costa` por la suya (F).
2. **Equivocado.** Se publicó el miércoles 11 a las 10:00 (C), y la medición se aceptó el jueves 12 (D).
3. **Correcto.** Bajó la del lunes 9, busca otra recién cuando vence y esa valía hasta el 16 (A, B). Además, con la del 11 lo rechaza (E).
4. **Sin sustento.** La clave estuvo a la vista (C), y pudo usarla otra persona. También pudo ser el propio aparato, roto o tapado. La firma pasa en los dos casos.
5. **Equivocado.** El único error es que la lista está vencida (F). Si el programa supiera de una revocación, mostraría también `certificate revoked`.

**La causa:** el programa se quedó con una lista verdadera y vigente, de antes de la revocación.

**El arreglo:**

- **En el programa:** buscar la lista todos los días, y no esperar a que venza.
- **En `sierra`:** publicar listas que valgan menos, por ejemplo un día. Así una lista vieja no puede usarse una semana. El precio es que un atraso de `sierra` frena la zona antes.

**`pluvio-31`** necesita un par de claves nuevo y un certificado nuevo. Otro certificado para la misma clave no sirve: la copia de la carpeta volvería a entrar. **`costa`** tiene que publicar una lista nueva. Sacar `-crl_check` haría pasar los aparatos y dejaría de mirar las revocaciones de las dos zonas.

**¿Revocar a `sierra`?** No corresponde. Se expuso la clave de un aparato, no la de `sierra`, y con la clave de un aparato no se firman certificados que pasen. Caerían todos los de la zona. Además, con `-crl_check` el programa ni siquiera se enteraría.

**Cómo se comprueba:** revocar un aparato de prueba, publicar, esperar un día sin tocar nada y ver que el programa lo rechaza. En el mismo momento, `pluvio-30` tiene que pasar.

**Lo que no se puede saber:** quién mandó los 300 mm, si alguien más copió la clave y si hubo otras mediciones falsas con valores creíbles entre el martes y el viernes.

El error más tentador es el 1: se aceptó algo revocado, así que parece que el programa no mira. La constancia que lo evita es la E, y la que explica lo que pasó es la B.

Va en el mismo orden que la consigna: podés leer una parte y corregir antes de pasar a la siguiente. Si usás un asistente, también sirve para revisar lo que te conteste.

Si no podés correr Python, seguí en papel cada envío de la parte 3.

## 1. Para quién se cifra

| Sala | Decisión | Qué la decide | Qué se hace |
| --- | --- | --- | --- |
| sala-3 | **Se cifra** | La huella entera coincide, y llegó por otro camino: una llamada a un número que ya se tenía | Cifrar |
| sala-5 | **Todavía no** | Las dos huellas vinieron en el mismo correo. Quien pudo cambiar la clave pudo cambiar también la huella | Llamar al número del contrato y pedir que lean la huella |
| sala-8 | **No se cifra** | Coinciden los cuatro caracteres de cada punta. Los del medio, no: es otra clave | No usarla. Averiguar por teléfono qué clave mandaron y pedirla de nuevo |

En la sala 8 no sabemos qué pasó. Pudo ser alguien en el camino, una clave vieja o un error. No hace falta saberlo para no usarla. Quien compara solo las puntas no se entera.

**La copia que se cifró igual.** Que no haya dado error no muestra nada sobre de quién es la clave: cifrar funciona con cualquier clave pública bien formada. La puede abrir quien tenga la privada de la clave que llegó, y no sabemos quién es. La sala 8 no va a poder abrirla con la clave cuya huella leyó.

**El objetivo 1 queda en «logrado»** si coinciden las tres decisiones con su dato y dijiste las dos cosas de la copia.

## 2. Qué se proyecta

| Envío | Decisión | El dato |
| --- | --- | --- |
| A | **Proyecta** | Cumple las seis |
| B | `clave` | `programacion-1` está retirada, aunque la firma pase |
| C | `firma` | No pasa con ninguna clave de la lista |
| D | **Proyecta** | Cumple las seis. El 52 no está gastado: C se rechazó |
| E | `copia` | El SHA-256 de lo que llegó no es el de la orden |
| F | `repetida` | Es A otra vez: el 51 ya se proyectó |
| G | `sala` | Es para la sala 5. También vale `copia`, porque no abre |
| H | `copia` | No abre con la clave de la sala 3 |
| I | `fecha` | Valía hasta el 6 de agosto |
| J | `firma` | No pasa para proyectar con ninguna clave |
| K | `firma` | Dice `programacion-2` y pasa con `tecnica-1` |
| L | `fecha` | Empieza a valer el 8 de agosto |

- **C.** La clave adjunta la manda la misma persona que firmó. Cualquiera puede hacer un par de claves, firmar y adjuntar la pública. Vale la clave que la sala cargó por otro camino.
- **E.** Lo que llegó no es lo que se firmó. Alguien pudo cambiar la copia en el camino: para cifrar algo que la sala 3 abra alcanza con su clave pública. Que abra no dice quién la mandó. También pudo ser un error de la cinemateca al adjuntar el archivo.
- **H.** La copia es la que dice la orden, pero se cifró para otra clave: acá, una anterior de la sala. Lo arregla la cinemateca. Comprueba la clave actual, cifra de nuevo y firma otra orden, porque el SHA-256 cambia. Desde la sala no se arregla aflojando una regla. Si guardó la clave anterior, puede abrirla con esa.

En J, la firma se hizo para otro uso, las pruebas de sonido. La salida no lo dice: alcanza con ver que para proyectar no pasa. `envios.py` muestra cómo se armó.

**El objetivo 2 queda en «logrado»** si coinciden los doce, cada uno con un dato cierto, y las tres explicaciones.

## 3. El programa

Las fallas del recibido son seis:

| Falla | Regla | Qué permite |
| --- | --- | --- |
| Mira y anota el número antes de comprobar nada | 6 | Un envío falso gasta el número, y el verdadero se rechaza. Es lo que le pasa a D |
| No mira `estado` ni `uso` | 1 | Órdenes con una clave retirada, o de otro uso |
| Alcanza con que `pasa_con` no esté vacía | 2 | Una firma de sonido, o de otra persona de programación, vale como si fuera de la clave que dice |
| Acepta `pasa_con_la_clave_adjunta` | 2 | Cualquiera manda su propia clave y su orden |
| No mira `desde` | 4 | Se proyecta antes de tiempo |
| No compara el SHA-256 | 5 | Se proyecta una copia cambiada en el camino |

Uno que cumple:

```python
def decidir(envio, lista, cumplidas, hoy, sala="sala-3"):
    orden = envio["orden"]
    clave = lista.get(envio["dice_ser"])
    if clave is None or clave["estado"] != "vigente" or clave["uso"] != "proyectar":
        return "clave"
    if envio["dice_ser"] not in envio["pasa_con"]:
        return "firma"
    if orden["sala"] != sala:
        return "sala"
    if not orden["desde"] <= hoy <= orden["hasta"]:
        return "fecha"
    if orden["sha256"] != envio["sha256_de_lo_que_llego"] or not envio["abre"]:
        return "copia"
    if orden["numero"] in cumplidas:
        return "repetida"
    cumplidas.append(orden["numero"])
    return "proyecta"
```

Los motivos pueden ir en otro orden. Lo que no puede cambiar es que el número se anote al final. Las fechas se comparan como texto porque van año, mes y día, con ceros.

**Más envíos para probar el tuyo.** Pegalo al final de tu `decidir.py`, fuera del `if __name__`, y corré el programa. El último renglón dice qué envíos decide mal:

```python
LISTA_2 = {"cabina-7": {"estado": "vigente", "uso": "proyectar"},
           "cabina-8": {"estado": "vigente", "uso": "proyectar"},
           "cabina-6": {"estado": "retirada", "uso": "proyectar"},
           "luces-2": {"estado": "vigente", "uso": "luces"}}


def envio_de_prueba(dice="cabina-7", pasa=("cabina-7",), adjunta=None, llega="aa", abre=True, **orden):
    orden = {"numero": 300, "sala": "sala-3", "desde": "2027-09-10", "hasta": "2027-09-12", "sha256": "aa", **orden}
    return {"orden": orden, "dice_ser": dice, "pasa_con": list(pasa), "pasa_con_la_clave_adjunta": adjunta,
            "sha256_de_lo_que_llego": llega, "abre": abre}


PRUEBAS = [
    ("bueno", envio_de_prueba(), "2027-09-11", {"proyecta"}),
    ("primer día", envio_de_prueba(), "2027-09-10", {"proyecta"}),
    ("último día", envio_de_prueba(), "2027-09-12", {"proyecta"}),
    ("un día antes", envio_de_prueba(), "2027-09-09", {"fecha"}),
    ("un día después", envio_de_prueba(), "2027-09-13", {"fecha"}),
    ("retirada", envio_de_prueba("cabina-6", ["cabina-6"]), "2027-09-11", {"clave"}),
    ("otro uso", envio_de_prueba("luces-2", ["luces-2"]), "2027-09-11", {"clave"}),
    ("no está en la lista", envio_de_prueba("cabina-9", []), "2027-09-11", {"clave", "firma"}),
    ("pasa con la de otro uso", envio_de_prueba(pasa=["luces-2"]), "2027-09-11", {"firma"}),
    ("pasa con otra buena", envio_de_prueba(pasa=["cabina-8"]), "2027-09-11", {"firma"}),
    ("clave adjunta", envio_de_prueba(pasa=[], adjunta=True), "2027-09-11", {"firma"}),
    ("otra sala", envio_de_prueba(sala="sala-9"), "2027-09-11", {"sala"}),
    ("copia cambiada", envio_de_prueba(llega="bb"), "2027-09-11", {"copia"}),
    ("no abre", envio_de_prueba(abre=False), "2027-09-11", {"copia"}),
]
mal = set()
for nombre, envio, hoy, valen in PRUEBAS:
    numeros = []
    if decidir(envio, LISTA_2, numeros, hoy) not in valen:
        mal.add(nombre)
    # Después de un rechazo, el bueno se proyecta. Después de proyectarlo, es repetido.
    despues = decidir(envio_de_prueba(), LISTA_2, numeros, "2027-09-11")
    if despues != ("repetida" if valen == {"proyecta"} else "proyecta"):
        mal.add(nombre + ", el número")
if decidir(envio_de_prueba(sala="sala-9"), LISTA_2, [], "2027-09-11", "sala-9") != "proyecta":
    mal.add("la usa otra sala")
print("Decide mal:", mal or "ninguno")
```

**El objetivo 3 queda en «logrado»** si nombraste las seis fallas, con qué permite cada una, si tu programa da lo mismo que la tabla de la parte 2 y si ahí dice `Decide mal: ninguno`.

## 4. Los certificados

| Certificado | Decisión | Qué lo muestra | Qué se hace |
| --- | --- | --- | --- |
| proy-04 | **Se acepta** | `OK`, con `-crl_check_all` y las dos listas | Comprobar la firma del parte |
| proy-09 | **Todavía no se sabe** | `OK`, pero falta `-crl_check_all`: OpenSSL recibió las listas y no las miró | Repetir con esa opción |
| proy-12 | **Se rechaza** | `error 23 at 0 depth`: está revocado él | Averiguar el motivo. Si fue la clave, emitir otro con un par nuevo |
| proy-15 | **Se rechaza** | `error 23 at 1 depth`, `CN = litoral`: la revocada es la intermedia | Emitirle uno desde una intermedia vigente. Lo mismo para todos los que firmó `litoral` |
| proy-18 | **Todavía no se sabe** | `error 12`: la lista de revocación está vencida | Conseguir la lista vigente y repetir |
| proy-21 | **Se rechaza** | Lo firmó `proy-04`, y `error 79`: no es una autoridad | Pedir uno a una intermedia y averiguar por qué `proy-04` firmó |

En `proy-09` y `proy-18`, mientras tanto, el parte no se acepta. La diferencia con un rechazo es el paso siguiente: falta un dato, no un certificado nuevo. «Se rechaza hasta tener la lista» también vale, si dijiste qué falta comprobar.

**Lo que el `OK` de `proy-04` no dice.** Valen dos cualesquiera de estas:

- que el parte lo haya firmado ese proyector: la firma se comprueba aparte, con la clave del certificado;
- que la película se haya pasado: la firma dice quién lo afirma;
- que nadie haya copiado la clave;
- que no lo hayan revocado después de la última lista;
- que el parte no sea uno viejo, repetido.

**El objetivo 4 queda en «logrado»** si coinciden las seis decisiones con su dato, si el paso siguiente sirve y si tus dos cosas son ciertas.

## 5. Cómo seguir

- **Los cuatro objetivos en «logrado»:** el desafío está cumplido. Guardá tu trabajo.
- **Alguno en «todavía no»:** corregí y repetí la parte que corresponde. Si necesitaste copiar la solución, cerrala y escribila de nuevo otro día, sin mirar.
- **Si un asistente te dijo otra cosa,** escribí su envío y correlo con los dos programas. Vale lo que dicen las seis reglas.

> **Fuente:** el caso, los programas y los envíos son propios. Los resultados salen de correrlos con cryptography 51.0.1, OpenSSL 3.0.13 y Python 3.12 y 3.14. Qué hace `-crl_check_all`, del [manual de OpenSSL](https://docs.openssl.org/3.0/man1/openssl-verification-options/), en inglés, que solo se enlaza.

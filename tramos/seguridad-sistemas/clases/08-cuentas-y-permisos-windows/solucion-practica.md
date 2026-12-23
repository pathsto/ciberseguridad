# Solución: decidir a mano y con una función

## Parte 1

- **AccessCheck:** la primera entrada le niega el acceso a la cuenta del Thread A. El sistema corta ahí y no mira las otras dos.
- **UAC:** `explorer.exe`, el escritorio, arranca con el token común. Los programas que abre una persona descienden de él y heredan ese token, salvo que se apruebe uno elevado.

| Nombre | Final del SID | ¿Propio de la máquina? | Tokens |
| --- | --- | --- | --- |
| `FUELLE\nelida` | 1001 | Sí | Los dos de Nélida |
| `FUELLE\ramiro` | 1002 | Sí | Ramiro |
| `FUELLE\celeste` | 1003 | Sí | Celeste |
| `FUELLE\Taller` | 1004 | Sí | Ramiro y los dos de Nélida |
| `FUELLE\Aprendices` | 1005 | Sí | Ramiro |
| `Everyone` | `S-1-1-0` | No, igual en todas | Todos |
| `BUILTIN\Users` | 545 | No, igual en todas | Todos |
| `BUILTIN\Administrators` | 544 | No, igual en todas | Nélida: en el común, solo para negar; en el elevado, para permitir y negar |

## Parte 2

| Pedido | Recorrido | Resultado | Entrada |
| --- | --- | --- | --- |
| 1 | La 1 niega `WD` y `AD`, que nadie pidió. La 2 da `RD`: no falta nada. | permitido | 2 |
| 2 | La 1 niega lo que se pide. | negado | 1 |
| 3 | La 1 no es para Celeste. La 2 da `RD`; faltan `WD` y `AD`. La 3 no es para ella. Se acaba la lista. | negado | ninguna |
| 4 | La 1 no es para Nélida. La 2 da `RD`. La 3 da `WD` y `AD`. | permitido | 3 |
| 5 | La 1 da `RD`. La 2 niega `RD`, que ya no falta. La 3 da `WD` y `AD`. | permitido | 3 |
| 6 | La 1 no es para Nélida. La 2 es para `Administrators`, que con este token cuenta para permitir. | permitido | 2 |

**El 3** tienta con la entrada 2, porque es para Celeste y le da algo. No la definió esa: concedió una parte y el pedido se negó por lo que nunca apareció.

**El 5** es el más raro. Alguien puso en la carpeta una negación de lectura para `Aprendices`, y Ramiro lee igual por el permiso puesto a su nombre en el archivo. Si la intención era que no leyera, sobra la entrada 1.

## Parte 3

| Token de Nélida | Leer `caja.txt` | Cambiar `agenda.txt` |
| --- | --- | --- |
| Común | negado, ninguna | negado, 1 |
| Como administrador | permitido, 2 | negado, 1 |
| Imaginario, sin el grupo | negado, ninguna | permitido, 2 |

- **Dónde se nota:** en `caja.txt`, quitar el SID o dejarlo solo para negar da igual, porque la entrada permite. En `agenda.txt` la entrada niega: con el SID presente corta y sin él no.
- **Elevar no sirve** en `agenda.txt`: con el token elevado la entrada 1 también vale. Habría que sacarla con `icacls agenda.txt /remove:d BUILTIN\Administrators`. Alcanza con esa, porque la 2 ya le da `M` a `Taller`, donde está Nélida.
- **Con sudo** el editor corre como root, otra cuenta. Elevado con UAC en el modo clásico, corre como Nélida, con el mismo SID y más usos habilitados.

## Parte 4

`caso.py` guarda SID; los nombres quedaron solo como variables, para que lo leas. La comparación no los usa, igual que en Windows.

Una función que cumple la regla:

```python
def decidir(token, lista, pedido):
    if lista is None:
        return "permitido", None
    faltan = set(pedido)
    for numero, entrada in enumerate(lista, start=1):
        uso = token.get(entrada["sid"])
        if uso is None:
            continue
        if entrada["tipo"] == "niega":
            if faltan & entrada["permisos"]:
                return "negado", numero
        elif uso == "habilitado":
            faltan = faltan - entrada["permisos"]
            if not faltan:
                return "permitido", numero
    return "negado", None
```

`continue` pasa a la entrada siguiente. La lista vacía no necesita un caso aparte: el bucle no da ninguna vuelta y llega al último `return`. Si la escribiste de otra forma y `check.sh` la acepta, también sirve.

Tropiezos comunes:

- Comparar la negación con `pedido` y no con `faltan`: falla en el pedido 5.
- Mirar primero todas las negaciones: también falla en el 5, porque ignora el orden.
- Tratar `"solo-negar"` como si el SID no estuviera: cambia `agenda.txt`.
- Escribir `if not lista` para el archivo sin lista: también atrapa la lista vacía, que es lo contrario.

**Qué demuestra:** que tu función da lo mismo que la de referencia en esos casos. **Qué no:** que un programa real funcione en un Windows de verdad. La función no mira niveles de integridad, privilegios, la cuenta dueña ni los permisos que un programa pide además de leer y escribir.

## Parte 5

**Los puntos del informe**

1. **Falso.** La entrada 2 es para el SID terminado en 1006, la cuenta borrada (dato E). La de ahora termina en 1009 (dato B). La entrada 2 no lo alcanza y, además, la 1 le niega `WD` y `AD` por `Becas`.
2. **Falso.** Ninguna entrada niega a `Administrators`: la 3 le permite todo. En el token común de Dora ese grupo es solo para negar, así que la 3 se saltea (dato C). La 4 le da `RD`, y siguen faltando `WD` y `AD`. Se niega por ninguna entrada.
3. **Correcto.** La entrada 4 le da `RD` a `Estudio`.
4. **No conviene.** Dora podría guardar, y la entrada 1 frenaría a quien esté en `Becas`, porque las negaciones del archivo van antes. Pero también podría cambiar y borrar el catálogo cualquier otra cuenta de la máquina.

**Los recorridos**

| Pedido | Recorrido | Resultado |
| --- | --- | --- |
| Fabián lee: `RD` | 1, niega algo que no pidió. 2, otro SID. 3, no está. 4 da `RD`. | permitido, 4 |
| Dora guarda, común: `RD`, `WD`, `AD` | 1 y 2, no son suyas. 3, solo para negar: se saltea. 4 da `RD`. Faltan `WD` y `AD`. | negado, ninguna |
| Dora guarda, como administrador | 1 y 2, no son suyas. 3 da `F`. | permitido, 3 |

**El cambio más chico:** una entrada a nombre de Dora con lo que le falta, como `icacls catalogo.txt /grant "CARRETE\dora:(WD,AD)"`. También son razonables `(W)`, que agrega los atributos que muchos programas piden al escribir, `(M)`, que suma borrar, o un grupo propio si va a haber más personas. La entrada 2 no le sirve a la cuenta nueva y conviene sacarla con `/remove:g` y el SID completo, con un `*` adelante, pero no es lo que frena a Dora: es otra tarea.

**Las pruebas:** Dora guarda con el editor sin elevar, y tiene que funcionar. Fabián, con su cuenta, intenta guardar, y tiene que fallar. Probar solo la primera no muestra si se abrió de más.

**Qué no se sabe:** si el editor real pide algo más que esos tres permisos; quién es la cuenta dueña, que puede cambiar la lista; si alguien usó la cuenta borrada antes de marzo; quién más está en `Estudio`, y por qué `Becas` no puede escribir.

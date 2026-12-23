# Una persona, dos tokens (9 min)

Nélida está en el grupo `Administrators`. Abre `caja.txt` y Windows contesta «Acceso denegado». Listado de ejemplo:

```text
C:\Taller> icacls caja.txt
1  caja.txt FUELLE\celeste:(M)
2           BUILTIN\Administrators:(F)
```

La entrada 2 parece hecha para ella. Falta mirar con qué token lo pidió.

## El token común y el elevado

**UAC** (*User Account Control*, control de cuentas de usuario) hace que, cuando entra una cuenta administradora, Windows arme dos tokens. Con el **común** corre todo lo que abre: el escritorio, el navegador, el editor. El **elevado** se usa solo cuando elige «Ejecutar como administrador» y acepta el aviso.

`whoami /all` muestra el token de la consola donde lo corrés. Estos son dos listados de ejemplo de Nélida, recortados a lo que importa:

```text
Consola común
FUELLE\nelida            S-1-5-21-1111111111-2222222222-3333333333-1001
BUILTIN\Administrators   S-1-5-32-544   Group used for deny only

Consola abierta como administrador
FUELLE\nelida            S-1-5-21-1111111111-2222222222-3333333333-1001
BUILTIN\Administrators   S-1-5-32-544   Mandatory group, Enabled by default, Enabled group, Group owner
```

La cuenta es la misma. Cambia el uso del grupo:

- **`Enabled group`:** cuenta para permitir y para negar.
- **`Group used for deny only`:** cuenta **solo para negar**. Las entradas que le permiten algo a ese grupo se saltean; las que le niegan algo, valen.

Con el token común, la entrada 2 de `caja.txt` se saltea. Se acaba la lista y el pedido se niega. Con el elevado, la misma entrada lo permite.

La página de Microsoft sobre UAC resume que del token común «se quitan» los SID de administración. El artículo de Mark Minasi citado abajo es más preciso: el SID sigue ahí, solo para negar. Así lo escribe el listado de ejemplo. En la práctica vas a buscar un archivo donde esa diferencia cambie la respuesta.

## Se parece a sudo, pero no es lo mismo

| | `sudo` en Linux, como se usa casi siempre | Elevar con UAC, en el modo clásico |
| --- | --- | --- |
| Quién corre el programa | Otra cuenta: root | La misma cuenta |
| Qué cambia | El número de usuario del proceso | El uso de los grupos y los privilegios del token |
| Qué se autoriza | Lo que diga la regla: puede ser un solo comando | El programa que se abre, con el token elevado completo |

Las dos sirven para lo mismo: que lo de todos los días corra con menos permiso.

Hay una excepción nueva. Windows 11 ofrece otro modo, la **protección de administrador** (*Administrator protection*). Viene desactivado, pero una organización puede activarlo. Ahí el programa elevado corre con una cuenta oculta distinta, así que una entrada a nombre de Nélida no lo alcanza. Esta clase usa el modo clásico.

## Lo que la lista no dice

Que la lista permita un pedido no asegura que el programa funcione:

- Antes de la lista, Windows compara **niveles de integridad**: un programa de nivel bajo no escribe en un archivo común, diga lo que diga la lista.
- Un token puede tener **privilegios** que saltean la lista, como el que usan los programas de copias de respaldo.
- La cuenta **dueña** del archivo puede, por defecto, leer y cambiar su lista aunque no pueda leer el archivo.
- El programa decide **qué pide**. Si un visor pide también escribir, una lista que solo da lectura lo frena.

Tampoco dice quién usó el archivo ni cuándo. Para eso hacen falta registros.

## Decidilo vos

Nélida necesita **leer** `caja.txt` todos los días, nunca cambiarlo. Le proponen tres arreglos:

1. `icacls caja.txt /grant Everyone:(F)`
2. Abrir siempre el editor como administrador.
3. `icacls caja.txt /grant FUELLE\nelida:(R)`

En papel: qué cambia cada uno, para quién, y qué dos pruebas harías después del que elijas.

## Para llevarte

- Windows compara SID, no nombres: los del token con los de la lista.
- La lista se recorre en orden. Corta una negación de algo que falta, o que ya no falte nada. Si se acaba antes, se niega.
- Los permisos de varias entradas se juntan. En Linux se usa una sola clase.
- Ser administrador no alcanza: en el token común ese grupo sirve solo para negar.

> **Fuente:** el uso «solo para negar» y la integridad, adaptados de [SID Attributes in an Access Token](https://learn.microsoft.com/en-us/windows/win32/secauthz/sid-attributes-in-an-access-token) y [Mandatory Integrity Control](https://learn.microsoft.com/en-us/windows/win32/secauthz/mandatory-integrity-control); el privilegio de respaldo, de [File security and access rights](https://learn.microsoft.com/en-us/windows/win32/fileio/file-security-and-access-rights). Son de Microsoft, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: resumen en español, casos y listados propios. Solo como referencia: [How User Account Control works](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/user-account-control/how-it-works); [Getting to Know User Account Control](https://learn.microsoft.com/en-us/previous-versions/tn-archive/cc512679(v=technet.10)), de Mark Minasi, que cuenta cómo se arma el token común; [Administrator protection](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/administrator-protection/), y [MS-DTYP](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-dtyp/4f1bbcbb-814a-4c70-a11e-2a5b8779a6f9), §2.5.3.2, para la cuenta dueña.

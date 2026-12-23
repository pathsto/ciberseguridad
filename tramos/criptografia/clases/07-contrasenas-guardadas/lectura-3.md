# Subir el costo sin avisarle a nadie (8 min)

Las computadoras se vuelven más rápidas y el costo que alcanzaba deja de alcanzar. El taller arrancó con 9 MiB y 2 pasadas, menos que el mínimo de la guía, y quiere pasar a 19 MiB y 2 pasadas. ¿Hay que pedirles a todos que cambien la contraseña?

## Qué dice cada registro

En la tabla, cada cuenta tiene cuatro datos:

| Dato | Ejemplo | Para qué |
| --- | --- | --- |
| función | `argon2id` | saber qué cálculo repetir |
| costo | 9216 KiB, 2 pasadas, 1 carril | repetirlo con los mismos números |
| salt | `02931735…` | repetirlo con el mismo valor al azar |
| resultado | `57dab568…` | comparar |

El costo se guarda **en cada registro**, no solo en la configuración del programa. Con otro costo, la misma contraseña y el mismo salt dan otro resultado. Si el programa usara siempre el costo nuevo, no podría comprobar a nadie que se haya registrado antes.

Gracias a eso conviven en la misma tabla registros viejos y nuevos.

## El único momento en que se puede

Para hacer el registro nuevo hace falta la contraseña, y el taller no la tiene. La tiene por un instante: cuando la persona la escribe para entrar. El programa aprovecha ese momento:

1. Calcula con el salt y el costo **del registro**.
2. Compara. Si no coincide, responde que no y **no toca nada**.
3. Si coincide y el costo es viejo, genera un salt nuevo, calcula con el costo nuevo y reemplaza el registro.
4. Deja entrar.

La persona no se entera. El orden es lo delicado: hasta el paso 2, lo que se escribió es solo lo que alguien **dice** que es la contraseña.

## Quien no vuelve

Con este método, el registro de quien no entra se queda como estaba. La guía describe dos salidas:

- **Borrar** los registros viejos después de un tiempo y pedir que esas personas recuperen la cuenta si vuelven.
- **Envolver**: usar el resultado viejo como entrada de la función nueva. No hace falta la contraseña. Hay que anotar en el registro que lleva los dos pasos, y reemplazarlo por uno común en el próximo ingreso.

## En un sistema real

Vas a escribir el alta y el ingreso a mano para ver cada pieza. Las bibliotecas mantenidas ya lo traen: `cryptography`, por ejemplo, guarda los cuatro datos en un solo texto, `$argon2id$v=19$m=19456,t=2,p=1$` seguido del salt y el resultado, y lo comprueba con una función. En un sistema con gente de verdad, usá eso o lo que traiga tu framework.

## Decidí vos

El taller subió el costo en mayo, y casi todos ya entraron. En junio aparece, en una carpeta pública, una copia de la tabla **de abril**. Antes del chequeo, pensá qué cambió para quien tiene esa copia y qué le pedirías a la gente.

## Para llevarte

- Quien se lleva la tabla prueba sin que nadie lo frene. Se guarda algo que solo sirve para comprobar.
- El salt, distinto por cuenta, obliga a trabajar cuenta por cuenta. No es secreto y no hace más lento cada cálculo.
- La función lenta encarece cada prueba. No salva a una contraseña de las más usadas.
- El costo va en el registro. Se sube cuando la persona entra, y después de comprobar.

> **Fuente:** adaptado de [Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html), «Upgrading the Work Factor» y «Upgrading Legacy Hashes», del equipo de OWASP Cheat Sheet Series, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, resumen, pasos y caso propios. Guardar el costo en cada registro lo recomienda también [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html), §3.1.1.2. El formato de un solo texto, de la [documentación de cryptography](https://cryptography.io/en/stable/hazmat/primitives/key-derivation-functions/); solo enlace.

# Referencia: las amenazas

## Para comprobar cualquier lista

| Pregunta | Si la respuesta es no |
|---|---|
| ¿Cada fila tiene un código que está en el diagrama? | Falta una pieza, o la fila habla de otro sistema |
| ¿El dato que nombra pasa por ese lugar? | Buscalo en el flujo. Si una constancia dice que no está, sacá la fila y anotá cuál |
| ¿Dice un solo hecho? | Partila en dos |
| ¿La categoría sale de lo que se pierde? | Volvé a la frase, no a lo grave que suena |
| ¿Cada «Sí» y cada «En parte» tienen constancia? | Pasala a «No consta» |
| ¿Cada «No consta» tiene una pregunta que alguien podría contestar? | Escribila, y a quién |
| ¿Cada fila dice qué se podría perder, sin dar pasos para lograrlo? | Sacá los pasos |
| ¿Dijiste qué lugares no recorriste? | Agregalo |

**Cantidad.** Seis a ocho es una medida para este proyecto. Seis filas que se pueden seguir valen más que veinte que no. El ejemplo trae nueve, para que tengas más con qué comparar. Que falte una categoría no está mal, si anotaste que hiciste la pregunta.

## El ejemplo completo: Cordel Azul

**Caso ficticio.** Tus filas pueden ser otras.

| N.º | Lugar | Categoría | Qué podría pasar | ¿Consta un control? | Qué falta preguntar |
|---|---|---|---|---|---|
| 1 | E1 | Spoofing | Alguien que dejó la empresa entra con «envíos» y carga un paquete que no existe | No consta (R3) | ¿Quién cambia esa contraseña y cuándo? |
| 2 | E2 | Spoofing | Alguien dice el código de otra persona y retira su paquete | No consta ninguno. Consta que no se pide nada más (R5) | ¿Cómo se entera quien lo esperaba? |
| 3 | E3 | Repudiation | Una empleada niega haber marcado una entrega y nadie puede mostrar quién fue | En parte (R6): quedan día y hora, y la cuenta es compartida | ¿Puede tener cada una su cuenta? |
| 4 | F6 | Information disclosure | Cualquiera escribe números seguidos y ve quién espera un paquete | No consta ninguno. Consta que la página muestra el nombre (R4) | ¿Hace falta mostrarlo? |
| 5 | F8 | Information disclosure | Alguien que compra lee en la hoja nombres y códigos de otras personas | No consta ninguno. Consta que está a la vista (R10) | ¿Dónde podría quedar guardada? |
| 6 | D1 | Tampering | Alguien sin permiso marca como retirado un paquete que sigue en el local | En parte (R8): «envíos» no abre Retiros | ¿Qué más puede escribir en la lista? |
| 7 | P3 | Elevation of privilege | La cuenta «envíos» ve los pendientes con sus códigos | Sí (R8), se probó el jueves | ¿Se repite la prueba cuando cambia el programa? |
| 8 | D1 | Denial of service | La lista se pierde y no se sabe de quién es cada paquete | En parte (R13): se recuperó desde el disco. El disco está en el mismo local | ¿Hay otra copia afuera? |
| 9 | P3 | Denial of service | Retiros falla y no se puede entregar | En parte (R9): el martes se entregó con la hoja. No consta si esas entregas se marcaron después | ¿Quién las carga cuando vuelve? |

Hay una en «Sí», cuatro en «En parte» y cuatro en «No consta».

**No se recorrieron:** Tampering y Denial of service en F1 a F5; P4 y D2, salvo por la fila 8. Va al informe.

### Lo que hacía dudar

- **La hoja está en dos filas y con signo contrario.** En la 9 ayuda: permite entregar cuando el programa falla. En la 5 es el problema: muestra los códigos. Sacarla resuelve una y rompe la otra. El control tiene que servir para las dos.
- **Fila 2 y fila 5.** Leer un código es una cosa; usarlo, otra. Son dos hechos y dos controles distintos.
- **R15 y la fila 5.** TLS no la toca: la hoja no viaja por internet. Si anotaste «alguien lee F1 en el camino», es otra fila, con «Sí» dicho y no probado.
- **Fila 1.** Que la cuenta sea compartida no es Spoofing: los choferes la usan con permiso. Lo es que la use quien ya no trabaja ahí.
- **El control de una fila puede crear otra.** Por R7, alguien dice tres códigos equivocados y nadie puede retirar durante treinta minutos: P3, Denial of service. Si la anotaste, vale.
- **Ninguna fila acusa a nadie.** Las constancias no dicen que haya faltado un paquete.

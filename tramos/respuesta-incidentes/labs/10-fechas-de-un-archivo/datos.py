"""Las seis fichas y qué historias cierran con cada una. Tiene las respuestas: abrilo después de terminar."""

SUPUESTOS = (
    ["Seis archivos de `guiones`. Caso ficticio. Se miraron el 2027-10-06 a las 12:00:00Z.",
     "«Ayer» es el 5 de octubre de 2027. Todas las horas están en UTC.",
     "",
     "Mientras resolvés las seis, suponé que:",
     "- el disco es ext4 y está montado con relatime;",
     "- el reloj de `guiones` anduvo siempre bien;",
     "- nadie escribió las fechas directo en el disco;",
     "- `tar` se usó para sacar el archivo, sin opciones que cambien las fechas;",
     "- una lectura, un cambio o una copia que la historia no cuenta no existió.",
     "",
     "Una historia es posible si alcanza para dejar esas cuatro fechas."],
    ["Six files from `guiones` (scripts). Fictional case. They were looked at on 2027-10-06 at 12:00:00Z.",
     "“Yesterday” is 5 October 2027. All times are in UTC.",
     "",
     "While you solve the six, assume that:",
     "- the disk is ext4 and is mounted with relatime;",
     "- the clock of `guiones` was always right;",
     "- nobody wrote the dates straight onto the disk;",
     "- `tar` was used to take the file out, without options that change the dates;",
     "- a read, a change or a copy that the story doesn't tell didn't happen.",
     "",
     "A story is possible if it is enough to leave those four dates."])

# archivo; contenido, metadatos, acceso y nacimiento; cuatro historias (español, inglés, fechas que no cierran). Sin ninguna, es posible.
FICHAS = {
    1: ("locucion.txt", ("2019-04-02T15:20:10Z", "2027-10-05T13:04:11Z", "2027-10-05T13:04:11Z", "2027-10-05T13:04:11Z"), [
        ("Está en este disco desde 2019. Ayer le cambiaron los permisos.",
         "It has been on this disk since 2019. Yesterday its permissions were changed.", "nacimiento acceso"),
        ("Ayer se sacó de un .tar que lo guardaba con fecha de 2019.",
         "Yesterday it was taken out of a .tar that kept it with a 2019 date.", ""),
        ("Ayer se copió, con `cp` y sin opciones, de un archivo de 2019.",
         "Yesterday it was copied, with `cp` and no options, from a 2019 file.", "contenido"),
        ("Ayer un programa lo creó y, en el mismo segundo, le puso esa fecha de contenido con `touch -m`.",
         "Yesterday a program created it and, in the same second, gave it that content date with `touch -m`.", "")]),
    2: ("aviso.txt", ("2026-11-20T18:00:05Z", "2027-10-05T22:41:30Z", "2026-11-20T18:00:05Z", "2026-11-20T18:00:05Z"), [
        ("Se creó en este disco en 2026. Ayer le cambiaron el nombre.",
         "It was created on this disk in 2026. Yesterday it was renamed.", ""),
        ("Se creó en este disco en 2026. Ayer le agregaron una línea.",
         "It was created on this disk in 2026. Yesterday a line was added to it.", "contenido"),
        ("Se creó en este disco en 2026. Ayer le agregaron una línea y, en el mismo segundo, le volvieron a poner la fecha de contenido de antes con `touch -m`.",
         "It was created on this disk in 2026. Yesterday a line was added to it and, in the same second, it was given back its earlier content date with `touch -m`.", ""),
        ("Se creó en 2026 en otro disco, también ext4. Ayer se trajo a este con `mv`.",
         "It was created in 2026 on another disk, also ext4. Yesterday it was brought to this one with `mv`.", "nacimiento")]),
    3: ("guion.txt", ("2027-10-04T14:10:00Z", "2027-10-04T14:10:00Z", "2027-10-04T14:25:00Z", "2027-09-01T12:00:00Z"), [
        ("Se guardó el 4 a las 14:10. Se leyó a las 14:25 y nunca más.",
         "It was saved on the 4th at 14:10. It was read at 14:25 and never again.", ""),
        ("Se guardó el 4 a las 14:10. Se leyó a las 14:25 y otra vez ayer a las 20:00.",
         "It was saved on the 4th at 14:10. It was read at 14:25 and again yesterday at 20:00.", "acceso"),
        ("Se guardó el 4 a las 14:10. Se leyó a las 14:25, y a las 15:00 le cambiaron los permisos.",
         "It was saved on the 4th at 14:10. It was read at 14:25, and at 15:00 its permissions were changed.", "metadatos"),
        ("Se guardó el 4 a las 14:10. Se leyó a las 14:25 y otra vez a las 18:00 del mismo día.",
         "It was saved on the 4th at 14:10. It was read at 14:25 and again at 18:00 the same day.", "")]),
    4: ("contactos.csv", ("2027-10-05T16:30:12Z",) * 4, [
        ("Alguien lo escribió por primera vez en ese segundo.",
         "Someone wrote it for the first time in that second.", ""),
        ("Se copió en ese segundo, con `cp` y sin opciones, de un archivo de marzo.",
         "It was copied in that second, with `cp` and no options, from a file from March.", ""),
        ("Existía desde marzo. En ese segundo, un editor guardó los cambios en un archivo nuevo y le puso el nombre del viejo.",
         "It had existed since March. In that second, an editor saved the changes in a new file and gave it the name of the old one.", ""),
        ("Se sacó en ese segundo de un .tar que lo guardaba con fecha de marzo.",
         "It was taken out in that second from a .tar that kept it with a date from March.", "contenido")]),
    5: ("turnos.txt", ("2028-01-15T09:00:00Z", "2027-10-05T19:00:00Z", "2027-10-05T18:20:00Z", "2027-10-05T18:20:00Z"), [
        ("Se creó ayer a las 18:20. A las 19:00 le agregaron una línea.",
         "It was created yesterday at 18:20. At 19:00 a line was added to it.", "contenido"),
        ("Se sacó ayer a las 18:20 de un .tar armado en otro equipo, que tenía el reloj adelantado. Nadie lo tocó más.",
         "It was taken out yesterday at 18:20 from a .tar made on another machine, whose clock was ahead. Nobody touched it again.", "metadatos"),
        ("Se creó ayer a las 18:20. A las 19:00 le pusieron esa fecha de contenido con `touch -m`.",
         "It was created yesterday at 18:20. At 19:00 it was given that content date with `touch -m`.", ""),
        ("Se sacó ayer a las 18:20 de un .tar armado en otro equipo, que tenía el reloj adelantado. A las 19:00 le cambiaron el nombre.",
         "It was taken out yesterday at 18:20 from a .tar made on another machine, whose clock was ahead. At 19:00 it was renamed.", "")]),
    6: ("jingle.txt", ("2027-03-10T10:00:00Z", "2027-10-05T21:07:45Z", "2027-06-02T08:15:00Z", "2027-10-05T21:07:45Z"), [
        ("Ayer se sacó de un .tar que lo guardaba con fecha de marzo.",
         "Yesterday it was taken out of a .tar that kept it with a date from March.", "acceso"),
        ("Ayer se copió con `cp -p` desde otro disco, también ext4.",
         "Yesterday it was copied with `cp -p` from another disk, also ext4.", ""),
        ("Está en este disco desde marzo. Se leyó en junio, y ayer le cambiaron el nombre.",
         "It has been on this disk since March. It was read in June, and yesterday it was renamed.", "nacimiento"),
        ("Ayer se trajo con `mv` desde otro disco, también ext4.",
         "Yesterday it was brought with `mv` from another disk, also ext4.", "")]),
}
POSIBLES = {n: {i for i, h in enumerate(historias, 1) if not h[2]} for n, (_, _, historias) in FICHAS.items()}
NO_CIERRA = {n: {i: set(h[2].split()) for i, h in enumerate(historias, 1) if h[2]} for n, (_, _, historias) in FICHAS.items()}

# La entrada que Iván ya había anotado. Se corrige con otra: no se borra.
ENTRADA = ("1,2027-10-05T16:30:12Z,2027-10-06T12:20:00Z,ivan,hecho,Alguien creó contactos.csv a las 16:30:12Z,,ficha 4,",
           "1,2027-10-05T16:30:12Z,2027-10-06T12:20:00Z,ivan,hecho,Someone created contactos.csv at 16:30:12Z,,card 4,")


def texto_fichas(en):
    renglones = list(SUPUESTOS[en])
    nombres = ("content", "metadata", "access", "birth") if en else ("contenido", "metadatos", "acceso", "nacimiento")
    for n, (archivo, fechas, historias) in FICHAS.items():
        renglones += ["", f"[{n}] {archivo}", *(f"    {nombre:<11} {fecha}" for nombre, fecha in zip(nombres, fechas))]
        renglones += [f"  {i}. {h[en]}" for i, h in enumerate(historias, 1)]
    return renglones

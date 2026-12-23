"""Dos datos que cumplen las reglas, y qué pasa cuando después se usan mal."""
import sqlite3

from markupsafe import escape

apellido = "D'Ávila"          # entre 1 y 60 caracteres: cumple
titulo = "Cambiar <b>vidrio</b>"  # entre 1 y 80 caracteres: cumple

con = sqlite3.connect(":memory:")
con.execute("CREATE TABLE reparaciones (apellido TEXT, titulo TEXT)")
con.execute("INSERT INTO reparaciones VALUES (?, ?)", (apellido, titulo))

print("1. El apellido, pegado en la consulta:")
try:
    print("  ", con.execute(
        "SELECT titulo FROM reparaciones WHERE apellido = '" + apellido + "'").fetchall())
except sqlite3.OperationalError as error:
    print("   error:", error)

print("2. El apellido, como parámetro:")
print("  ", con.execute(
    "SELECT titulo FROM reparaciones WHERE apellido = ?", (apellido,)).fetchall())

print("3. El título, pegado en la página:")
print("  ", "<h1>" + titulo + "</h1>")

print("4. El título, escapado como lo hace la plantilla:")
print("  ", "<h1>" + str(escape(titulo)) + "</h1>")

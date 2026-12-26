"""Los seis cambios de la práctica: archivo, texto que sale y texto que entra.
The six changes of the practice: file, text that goes out and text that comes in.

El laboratorio los aplica sobre una copia. No dice cuál rompe algo: eso lo decidís vos.
"""

GUARDAR = '''\
        base = abrir()
        base.execute(
            "INSERT INTO arreglos (titulo, detalle, sector, creado_por) VALUES (?, ?, ?, ?)",
            (datos["titulo"], datos["detalle"], datos["sector"], PERSONA),
        )
        base.commit()
'''
RECHAZAR = '''\
        if errores:
            pagina = render_template("nuevo.html", datos=datos, errores=errores, sectores=SECTORES)
            return pagina, 422
'''

CAMBIOS = {
    1: [("app.py", "FROM arreglos ORDER BY id DESC", "FROM arreglos WHERE estado = 'nuevo' ORDER BY id DESC")],
    2: [("app.py", "        base.commit()\n", "")],
    3: [("app.py", RECHAZAR + GUARDAR, GUARDAR + RECHAZAR)],
    4: [("reglas.py", "def buscar_errores(datos):", "def revisar_campos(datos):"),
        ("app.py", "import SECTORES, buscar_errores, limpiar", "import SECTORES, limpiar, revisar_campos"),
        ("app.py", "errores = buscar_errores(datos)", "errores = revisar_campos(datos)")],
    5: [("app.py", '(datos["titulo"], datos["detalle"], datos["sector"], PERSONA)',
         '(datos["titulo"], datos["titulo"], datos["sector"], PERSONA)')],
    6: [("reglas.py", '    if datos["sector"] not in SECTORES:\n        errores["sector"] = "Elegí un sector de la lista."\n', "")],
}

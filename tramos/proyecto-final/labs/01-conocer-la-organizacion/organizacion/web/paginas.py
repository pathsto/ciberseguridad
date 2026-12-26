"""El HTML de la web, sin plantillas ni nada que instalar."""
from html import escape as e


def marco(titulo, cuerpo, persona=None):
    menu = ""
    if persona:
        enlaces = " · ".join(f'<a href="/{n}">{n}</a>'
                             for n in ("prendas", "pedidos", "prestamos", "archivos"))
        menu = (f"<p>{e(persona['nombre'])} ({e(persona['rol'])}) · {enlaces}</p>"
                + formulario("/salir", "Salir"))
    return (f'<!doctype html><html lang="es"><meta charset="utf-8"><title>{e(titulo)}</title>'
            f"<h1>La Percha Andariega</h1>{menu}<h2>{e(titulo)}</h2>{cuerpo}</html>")


def formulario(accion, boton, campos=""):
    return f'<form method="post" action="{accion}">{campos}<button>{boton}</button></form>'


def campo(nombre, tipo="text"):
    return f'<label>{nombre} <input name="{nombre}" type="{tipo}"></label> '


def ingreso():
    return formulario("/ingresar", "Entrar", campo("usuario") + campo("clave", "password"))


def prendas(filas):
    items = "".join(f'<li><a href="/prendas/{f["id"]}">{e(f["nombre"])}</a>, talle '
                    f'{e(f["talle"])}, caja {e(f["caja"])}: {e(f["estado"])}</li>' for f in filas)
    return ('<form action="/prendas"><label>buscar <input name="buscar"></label> '
            f"<button>Buscar</button></form><ul>{items}</ul>")


def prenda(fila, puede_pedir):
    texto = (f'<p>Prenda {fila["id"]}: {e(fila["nombre"])}, talle {e(fila["talle"])}, '
             f'caja {e(fila["caja"])}. Estado: {e(fila["estado"])}.</p>')
    if puede_pedir:
        texto += formulario("/pedidos", "Pedir",
                            f'<input type="hidden" name="prenda" value="{fila["id"]}">'
                            + campo("desde", "date") + campo("hasta", "date") + campo("nota"))
    return texto


def pedidos(filas, persona):
    partes = []
    for f in filas:
        partes.append(f'<li>Pedido {f["id"]}: {e(f["prenda"])}, para {e(f["grupo"])}, del '
                      f'{e(f["desde"])} al {e(f["hasta"])}: {e(f["estado"])}. Nota: {f["nota"]}')
        if f["estado"] == "pendiente" and persona["rol"] == "prestamos":
            partes.append(formulario(f'/pedidos/{f["id"]}/aceptar', "Aceptar"))
        if f["estado"] != "cancelado" and persona["rol"] in ("grupo", "prestamos"):
            partes.append(formulario(f'/pedidos/{f["id"]}/cancelar', "Cancelar"))
        partes.append("</li>")
    return "<ul>" + "".join(partes) + "</ul>"


def prestamos(filas, persona):
    partes = []
    for f in filas:
        partes.append(f'<li><a href="/prestamos/{f["id"]}">Préstamo {f["id"]}</a>: '
                      f'{e(f["prenda"])}, {e(f["grupo"])}, {e(f["estado"])}')
        if persona["rol"] == "deposito" and f["estado"] == "reservado":
            partes.append(formulario(f'/prestamos/{f["id"]}/entregar', "Entregar"))
        if persona["rol"] == "deposito" and f["estado"] == "entregado":
            partes.append(formulario(f'/prestamos/{f["id"]}/devolver', "Devolver"))
        partes.append("</li>")
    return "<ul>" + "".join(partes) + "</ul>"


def prestamo(f):
    return (f'<p>Préstamo {f["id"]}: {e(f["prenda"])}, del {e(f["desde"])} al {e(f["hasta"])}. '
            f'Estado: {e(f["estado"])}.</p><p>Grupo: {e(f["grupo"])}. Contacto: '
            f'{e(f["contacto"])}, {e(f["correo"])}, {e(f["telefono"])}.</p>')


def informe(filas):
    return "<ul>" + "".join(f'<li>{e(f["grupo"])}: {f["cuantos"]} préstamos</li>'
                            for f in filas) + "</ul>"


def archivos(nombres):
    return "<ul>" + "".join(f'<li><a href="/archivos/{e(n)}">{e(n)}</a></li>'
                            for n in nombres) + "</ul>"

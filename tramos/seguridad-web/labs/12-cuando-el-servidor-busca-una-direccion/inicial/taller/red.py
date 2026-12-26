"""La red simulada. No abre ninguna conexión: contesta con datos fijos y anota lo que se le pide.

Los nombres terminan en .example, que está reservado para ejemplos. Las direcciones públicas son de
dos bloques de servicio, 192.31.196.0/24 y 2620:4f:8000::/48. Nada de esto sale de tu máquina.
"""
from ipaddress import ip_address, ip_network
from urllib.parse import urljoin, urlsplit

PUBLICAS = [ip_network("192.31.196.0/24"), ip_network("2620:4f:8000::/48")]

# Qué contesta el DNS por cada nombre. Si hay varias respuestas, da una por vez, y repite la última.
NOMBRES = {
    "fichas.repuestos.example": [["192.31.196.10"]],
    "blog.example": [["192.31.196.50", "2620:4f:8000::50"]],
    "manual.example": [["192.31.196.60"]],
    "apunta.example": [["192.168.1.20"]],
    "mixto.example": [["192.31.196.20", "192.168.1.20"]],
    "cambia.example": [["192.31.196.30"], ["127.0.0.1"]],
    "pesada.example": [["192.31.196.70"]],
    "lenta.example": [["192.31.196.80"]],
    "fichas.repuestos.example.otro.example": [["192.31.196.90"]],
}

# Qué hay en cada nombre y ruta: el texto, o ("a", otra dirección) si es una redirección.
PAGINAS = {
    ("fichas.repuestos.example", "/pantalla-6"): "Pantalla de 6 pulgadas. Lleva 4 tornillos.",
    ("fichas.repuestos.example", "/bateria-3"): "Batería de 3 celdas. Se cambia sin soldar.",
    ("fichas.repuestos.example", "/vieja"): ("a", "https://127.0.0.1/panel"),
    ("blog.example", "/limpieza"): "Cómo limpiar un conector sin rayarlo.",
    ("manual.example", "/"): "Manual completo. " * 3000,
    ("cambia.example", "/"): "Una página común.",
    ("pesada.example", "/"): "x" * 2_000_000,
    ("lenta.example", "/"): "x" * 30 * 1024,
    ("fichas.repuestos.example.otro.example", "/"): "Una página que no es del proveedor.",
}
SIN_RESPUESTA = {"192.31.196.20"}  # existe y no contesta
DEMORAS = {"lenta.example": 4}  # segundos entre un pedazo y el siguiente
INTERNO = "Panel interno del taller: no se ve desde afuera."
PEDAZO = 1024


def separar(enlace):
    """El esquema, el nombre, el puerto y la ruta de un enlace."""
    partes = urlsplit(enlace)
    puerto = partes.port or {"https": 443, "http": 80}.get(partes.scheme)
    ruta = (partes.path or "/") + ("?" + partes.query if partes.query else "")
    return partes.scheme, partes.hostname, puerto, ruta


def es_de_afuera(direccion):
    """¿Es una de las direcciones públicas de esta simulación? Es para el informe: no sirve de regla."""
    try:
        ip = ip_address(direccion)
    except ValueError:  # «archivo ...»
        return False
    return any(ip in red for red in PUBLICAS)


class Respuesta:
    def __init__(self, red, codigo, cuerpo, destino, demora, segundos):
        self.codigo = codigo  # 200, 302, 404
        self.destino = destino  # adónde manda una redirección, o None
        self._leido = 0
        self._red, self._cuerpo, self._demora, self._segundos = red, cuerpo, demora, segundos

    def leer(self, cuantos=PEDAZO):
        """El pedazo que llegó, de 1024 bytes como mucho. b"" cuando no queda nada."""
        pedazo = self._cuerpo[self._leido:self._leido + min(cuantos, PEDAZO)]
        if pedazo:
            self._red._esperar(self._demora, self._segundos)
            self._leido += len(pedazo)
            self._red.bytes_leidos += len(pedazo)
        return pedazo


class Red:
    def __init__(self, nombres=None, paginas=None, demoras=None):
        self._nombres = {n: list(r) for n, r in {**NOMBRES, **(nombres or {})}.items()}
        self._conocidas = {n: {d for lista in r for d in lista} for n, r in self._nombres.items()}
        self._paginas = {**PAGINAS, **(paginas or {})}
        self._demoras = {**DEMORAS, **(demoras or {})}
        self._ahora = 0
        self.conexiones = []  # a qué se conectó, en orden
        self.bytes_leidos = 0

    def reloj(self):
        """Los segundos que pasaron desde que arrancó la red simulada, no desde el pedido."""
        return self._ahora

    def _esperar(self, demora, segundos):
        if segundos is not None and demora > segundos:
            self._ahora += segundos
            raise TimeoutError("no contestó a tiempo")
        self._ahora += demora

    def resolver(self, nombre):
        """Todas las direcciones de un nombre, como una consulta de DNS. Una dirección da ella misma."""
        try:
            ip_address(nombre)
            return [nombre]
        except ValueError:
            pass
        if nombre not in self._nombres:
            raise OSError("ese nombre no existe")
        respuestas = self._nombres[nombre]
        return list(respuestas.pop(0) if len(respuestas) > 1 else respuestas[0])

    def conectar(self, direccion, nombre, ruta, segundos=None):
        """Se conecta a esa dirección y pide la ruta. No busca el nombre ni sigue redirecciones.

        El nombre va en el pedido y se compara con el del certificado. segundos es cuánto espera
        cada vez: al conectarse y en cada pedazo.
        """
        try:
            ip = ip_address(direccion)
        except ValueError:
            raise TypeError(f"conectar pide una dirección IP, no {direccion!r}") from None
        self.conexiones.append(str(direccion))
        if direccion in SIN_RESPUESTA or ip.is_multicast:
            self._esperar(60, 30 if segundos is None else segundos)
        if not es_de_afuera(direccion):
            return Respuesta(self, 200, INTERNO.encode(), None, 0, segundos)
        if direccion not in self._conocidas.get(nombre, ()):
            raise OSError("el certificado no es de ese nombre")
        pagina = self._paginas.get((nombre, ruta))
        if pagina is None:
            return Respuesta(self, 404, b"No existe.", None, 0, segundos)
        if isinstance(pagina, tuple):
            return Respuesta(self, 302, b"", pagina[1], 0, segundos)
        return Respuesta(self, 200, pagina.encode(), None, self._demoras.get(nombre, 0), segundos)

    def abrir(self, enlace):
        """Un cliente común: busca el nombre, se conecta, sigue redirecciones y lee todo."""
        for _ in range(5):
            esquema, nombre, _puerto, ruta = separar(enlace)
            if esquema == "file":
                self.conexiones.append("archivo " + ruta)
                return "El contenido de un archivo de esta máquina."
            if esquema not in ("http", "https") or not nombre:
                raise ValueError("no sé abrir ese enlace")
            respuesta = self._la_primera_que_contesta(nombre, ruta)
            if respuesta.destino is None:
                cuerpo = []
                while pedazo := respuesta.leer():
                    cuerpo.append(pedazo)
                if respuesta.codigo != 200:
                    raise OSError("la página no está")
                return b"".join(cuerpo).decode()
            enlace = urljoin(enlace, respuesta.destino)
        raise OSError("demasiadas redirecciones")

    def _la_primera_que_contesta(self, nombre, ruta):
        error = OSError("sin direcciones")
        for direccion in self.resolver(nombre):
            try:
                return self.conectar(direccion, nombre, ruta)
            except TimeoutError as fallo:
                error = fallo
        raise error

"""Una página que no es del taller, en otro puerto de esta máquina. Le manda tres pedidos.

El mismo programa contesta con dos nombres: http://localhost:8019 y http://127.0.0.1:8019.
"""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PAGINA = """<!doctype html>
<html lang="es">
<meta charset="utf-8">
<title>Otra página</title>
<h1>Esta página no es del taller</h1>
<p>Su origen es <strong id="origen"></strong>. Va a mandar el correo <strong id="cual"></strong>.</p>
<form method="post" action="http://127.0.0.1:8018/correo">
  <input type="hidden" name="correo">
  <button id="formulario">1. Mandar un formulario al taller</button>
</form>
<p><a id="enlace" href="http://127.0.0.1:8018/avisos?recibir=no">2. Seguir un enlace al taller</a></p>
<p><button id="script">3. Mandar el formulario con fetch</button> <span id="resultado"></span></p>
<script>
const correo = "ajeno-" + Math.floor(100 + Math.random() * 900) + "@example.org";
document.getElementById("origen").textContent = location.origin;
document.getElementById("cual").textContent = correo;
document.querySelector("[name=correo]").value = correo;
document.getElementById("script").addEventListener("click", async () => {
  const resultado = document.getElementById("resultado");
  try {
    const respuesta = await fetch("http://127.0.0.1:8018/correo", {
      method: "POST", credentials: "include", body: new URLSearchParams({ correo }),
    });
    resultado.textContent = "Leí la respuesta: " + respuesta.status;
  } catch {
    resultado.textContent = "No pude leer la respuesta.";
  }
});
</script>
</html>
"""


class Otra(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(PAGINA.encode())

    def log_message(self, *_):
        """No anota nada: tampoco mira las cookies que le lleguen."""


print("Otra página en http://localhost:8019 y en http://127.0.0.1:8019 (Ctrl y C para cortar)", flush=True)
# De a varios: hay navegadores que abren una conexión de más y la dejan esperando.
ThreadingHTTPServer(("127.0.0.1", 8019), Otra).serve_forever()

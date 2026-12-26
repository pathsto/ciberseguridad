// Muestra los horarios libres que da el servicio de turnos.
const CLAVE = "@TURNOS@";
const horarios = document.getElementById("horarios");

async function mostrar() {
  try {
    const respuesta = await fetch("https://servicio.invalid/turnos", { headers: { "X-Clave": CLAVE } });
    if (!respuesta.ok) throw new Error(respuesta.status);
    horarios.textContent = (await respuesta.json()).join(", ");
  } catch {
    horarios.textContent = "no se pudieron consultar";
  }
}

mostrar();

// El botón «Marcar en curso». Hoy dice «Listo.» pase lo que pase: se corrige en la parte 5.
// The “Marcar en curso” button. Today it says “Listo.” (done) whatever happens: part 5 fixes that.
const boton = document.querySelector("#empezar");
const estado = document.querySelector("#estado");
const aviso = document.querySelector("#aviso");

async function empezar() {
  aviso.textContent = "Enviando…";
  await fetch("/api/arreglos/" + boton.dataset.numero + "/estado", {
    method: "POST",
    body: JSON.stringify({ estado: "en_curso" }),
  });
  aviso.textContent = "Listo.";
}

if (boton) {
  boton.addEventListener("click", empezar);
}

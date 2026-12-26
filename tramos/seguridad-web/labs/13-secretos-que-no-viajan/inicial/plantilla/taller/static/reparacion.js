// Cuenta cuántos caracteres quedan para el comentario.
const texto = document.getElementById("texto");
const quedan = document.getElementById("quedan");

function contar() {
  quedan.textContent = `Quedan ${500 - texto.value.length}.`;
}

texto.addEventListener("input", contar);
contar();

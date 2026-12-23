// Muestra el costo del tipo elegido. El que se guarda lo calcula el servidor.
const tipo = document.getElementById("tipo");
const costo = document.getElementById("costo");

function ajustar() {
  costo.textContent = tipo.selectedOptions[0].dataset.costo;
}

tipo.addEventListener("change", ajustar);
ajustar();

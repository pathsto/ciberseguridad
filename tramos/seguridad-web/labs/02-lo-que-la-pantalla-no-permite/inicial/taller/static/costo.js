// Pone en el campo oculto el costo del tipo elegido.
const tipo = document.getElementById("tipo");
const costo = document.getElementById("costo");

function ajustar() {
  costo.value = tipo.selectedOptions[0].dataset.costo;
}

tipo.addEventListener("change", ajustar);
ajustar();

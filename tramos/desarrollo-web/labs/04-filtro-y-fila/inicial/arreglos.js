// 1. Buscar en la página lo que vamos a usar.
const filtro = document.querySelector("#filtro");
const filas = document.querySelector("#filas");
const aviso = document.querySelector("#aviso");

// 2. Armar el texto del aviso.
function resumen(visibles, total) {
  if (visibles === 0) {
    return "Ningún arreglo coincide.";
  } else if (visibles === 1) {
    return "Se ve 1 de " + total + ".";
  } else {
    return "Se ven " + visibles + " de " + total + ".";
  }
}

// 3. Dejar a la vista solo las filas del estado elegido. Hay cuatro huecos para completar.
function filtrar() {
  const elegido = filtro.value;
  let visibles = 0;
  for (const fila of filas.rows) {
    const coincide = ____;
    fila.hidden = ____;
    if (coincide) {
      ____;
    }
  }
  aviso.textContent = resumen(visibles, filas.rows.length);
}

filtro.addEventListener("____", filtrar);
filtrar();

// 4. Agregar una fila desde el formulario. Esta parte la escribís vos.

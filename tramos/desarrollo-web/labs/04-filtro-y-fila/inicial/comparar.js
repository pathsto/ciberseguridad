const macetas = ["regada", "seca", "seca"];

function contar(lista, buscado) {
  let total = 0;
  for (const estado of lista) {
    if (estado === buscado) {
      total = total + 1;
    }
  }
  return total;
}

console.log("Secas: " + contar(macetas, "seca"));

// La etiqueta sale de los datos que dejó el servidor en la página.
const etiqueta = document.getElementById("etiqueta");
etiqueta.textContent = REPARACION.numero + " · " + REPARACION.equipo;

// Los comentarios se piden aparte y se agregan a la lista.
async function mostrarComentarios() {
  const lista = document.getElementById("comentarios");
  const respuesta = await fetch(lista.dataset.ruta);
  for (const comentario of await respuesta.json()) {
    const renglon = document.createElement("li");
    renglon.innerHTML = comentario.nombre + ": " + comentario.texto;
    lista.append(renglon);
  }
}

mostrarComentarios();

// Usa la página como la usaría una persona y muestra el resultado al pie. No la edites.
// Este archivo se carga antes que arreglos.js, para enterarse también de sus errores.
(function () {
  "use strict";

  const renglones = [];
  let errores = 0;
  let seguiaDeLargo = false;

  function informar(bien, texto) {
    renglones.push((bien ? "bien  " : "FALLA ") + texto);
  }

  window.addEventListener("error", function () {
    errores = errores + 1;
  });

  // Si nadie frenó el envío, se anota y se frena acá, para poder terminar las pruebas.
  window.addEventListener("submit", function (evento) {
    if (!evento.defaultPrevented) {
      seguiaDeLargo = true;
      evento.preventDefault();
    }
  });

  const hallar = (selector) => document.querySelector(selector);
  const todas = () => [...hallar("#filas").rows];
  const seVe = (fila) => getComputedStyle(fila).display !== "none" && getComputedStyle(fila).visibility === "visible";
  const visibles = () => todas().filter(seVe);
  const celdas = (fila) => [...fila.cells].map((c) => c.textContent.trim());
  const aviso = () => hallar("#aviso").textContent.trim();

  function elegir(estado) {
    hallar("#filtro").value = estado;
    hallar("#filtro").dispatchEvent(new Event("input", { bubbles: true }));
    hallar("#filtro").dispatchEvent(new Event("change", { bubbles: true }));
  }

  function cargar(titulo, sector) {
    hallar("#titulo").value = titulo;
    hallar("#sector").value = sector;
    hallar("#carga button").click();
  }

  function esperar(que, cuantas, texto) {
    const ve = visibles().length;
    informar(ve === cuantas, que + ": " + cuantas + " a la vista" + (ve === cuantas ? "" : ", y hay " + ve));
    informar(aviso() === texto, que + ": el aviso dice «" + texto + "»" + (aviso() === texto ? "" : ", y dice «" + aviso() + "»"));
  }

  function probar() {
    informar(errores === 0, "arreglos.js carga sin errores" + (errores === 0 ? "" : ": mirá la consola"));

    elegir("");
    esperar("Todos", 3, "Se ven 3 de 3.");
    elegir("en_curso");
    esperar("En curso", 2, "Se ven 2 de 3.");
    elegir("cerrado");
    esperar("Cerrados", 1, "Se ve 1 de 3.");
    elegir("nuevo");
    esperar("Nuevos, sin coincidencias", 0, "Ningún arreglo coincide.");
    elegir("");
    esperar("Todos, otra vez", 3, "Se ven 3 de 3.");

    cargar("Timbre roto", "Entrada");
    const primera = todas()[0] ? celdas(todas()[0]) : [];
    informar(!seguiaDeLargo, "al agregar, la página no se va" + (seguiaDeLargo ? ": falta frenar el envío" : ""));
    informar(todas().length === 4, "al agregar uno hay 4 filas" + (todas().length === 4 ? "" : ", y hay " + todas().length));
    informar(primera.length === 4, "la fila de arriba tiene 4 celdas" + (primera.length === 4 ? "" : ", y tiene " + primera.length));
    informar(
      primera.join("|").toLowerCase() === "sin guardar|timbre roto|entrada|nuevo",
      "la fila de arriba es la nueva: sin guardar, título, sector, Nuevo",
    );
    informar(hallar("#titulo").value === "", "el campo del título queda vacío");
    esperar("Todos, con la fila nueva", 4, "Se ven 4 de 4.");
    elegir("nuevo");
    esperar("Nuevos, con la fila nueva", 1, "Se ve 1 de 4.");

    elegir("cerrado");
    cargar("Puerta que no cierra", "Patio");
    const elegido = hallar("#filtro").value;
    const tocan = elegido === "" ? 5 : elegido === "en_curso" ? 2 : elegido === "nuevo" ? 2 : 1;
    const texto = tocan === 1 ? "Se ve 1 de 5." : "Se ven " + tocan + " de 5.";
    esperar("al agregar con el filtro puesto, lo que se ve coincide con lo elegido", tocan, texto);

    elegir("");
    let antes = todas().length;
    cargar("", "Patio");
    informar(todas().length === antes, "con el título vacío no agrega nada");

    for (const titulo of ["<b>gotera</b>", "Canilla <la del patio>", "Luz & timbre: 2 < 3"]) {
      antes = todas().length;
      cargar(titulo, "Patio");
      const celda = todas().length === antes + 1 ? todas()[0].cells[1] : null;
      informar(
        celda && celda.textContent.trim() === titulo && !celda.querySelector("b, la"),
        "el título «" + titulo + "» se ve tal como se escribió",
      );
    }
    informar(errores === 0, "ningún error mientras se usaba la página" + (errores === 0 ? "" : ": mirá la consola"));
  }

  window.addEventListener("DOMContentLoaded", function () {
    try {
      probar();
    } catch (error) {
      informar(false, "las pruebas no pudieron terminar: " + error.message);
    }
    const fallas = renglones.filter((r) => r.startsWith("FALLA")).length;
    renglones.push("", fallas === 0 ? "Todo bien." : fallas + " para corregir.");
    const salida = document.createElement("pre");
    salida.id = "resultado";
    salida.textContent = renglones.join("\n");
    document.querySelector("main").append(salida);
  });
})();

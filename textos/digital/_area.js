/* ÁREA: DIGITAL Y FPGA  ·  simulaciones/digital/
   Cambia solo lo que hay entre comillas "…". Si necesitas comillas dentro de un texto, usa «».
   Cada ficha de esta área tiene su propio archivo de textos en esta carpeta. */
area({
  imagen: "imagenes/area-digital.webp",   // foto del botón del área (con fondo transparente)
  icono: "puerta",   // se usa si no hay foto
  es: { nombre: "Digital y FPGA",
        descripcion: "Puertas lógicas y circuitos combinacionales." },
  eu: { nombre: "Digitala eta FPGA",
        descripcion: "Ate logikoak eta zirkuitu konbinazionalak." },

  /* Orden de las fichas en la lista y en Anterior / Siguiente (nombre de su archivo de textos).
     Una ficha que no esté aquí sale al final. */
  orden: [
    "puertas-logicas", "logica-siguelineas"
  ]
});

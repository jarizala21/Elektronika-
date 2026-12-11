/* ÁREA: INDUSTRIAL Y PLC  ·  simulaciones/plc/
   Cambia solo lo que hay entre comillas "…". Si necesitas comillas dentro de un texto, usa «».
   Cada ficha de esta área tiene su propio archivo de textos en esta carpeta. */
area({
  imagen: "imagenes/area-plc.webp",   // foto del botón del área (con fondo transparente)
  icono: "plc",   // se usa si no hay foto
  es: { nombre: "Industrial y PLC",
        descripcion: "Automatismos programables con PLC." },
  eu: { nombre: "Industriala eta PLCa",
        descripcion: "PLC bidezko automatismo programagarriak." },

  /* Orden de las fichas en la lista y en Anterior / Siguiente (nombre de su archivo de textos).
     Una ficha que no esté aquí sale al final. */
  orden: [
    "marcha-paro-plc", "grafcet"
  ]
});

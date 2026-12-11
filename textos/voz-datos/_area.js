/* ÁREA: VOZ Y DATOS  ·  simulaciones/voz-datos/
   Cambia solo lo que hay entre comillas "…". Si necesitas comillas dentro de un texto, usa «».
   Cada ficha de esta área tiene su propio archivo de textos en esta carpeta. */
area({
  imagen: "imagenes/area-voz-datos.webp",   // foto del botón del área (con fondo transparente)
  icono: "pc",   // se usa si no hay foto
  es: { nombre: "Voz y datos",
        descripcion: "El ordenador por dentro: hardware y discos." },
  eu: { nombre: "Ahotsa eta datuak",
        descripcion: "Ordenagailua barrutik: hardwarea eta diskoak." },

  /* Orden de las fichas en la lista y en Anterior / Siguiente (nombre de su archivo de textos).
     Una ficha que no esté aquí sale al final. */
  orden: [
    "partes-ordenador", "hdd-ssd", "particiones-formateo", "clonado-disco"
  ]
});

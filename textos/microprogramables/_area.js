/* ÁREA: MICROPROGRAMABLES  ·  simulaciones/microprogramables/
   Cambia solo lo que hay entre comillas "…". Si necesitas comillas dentro de un texto, usa «».
   Cada ficha de esta área tiene su propio archivo de textos en esta carpeta. */
area({
  imagen: "imagenes/area-microprogramables.webp",   // foto del botón del área (con fondo transparente)
  icono: "chip",   // se usa si no hay foto
  es: { nombre: "Microprogramables",
        descripcion: "Arduino, sensores y programación." },
  eu: { nombre: "Mikroprogramagarriak",
        descripcion: "Arduinoa, sentsoreak eta programazioa." },

  /* Orden de las fichas en la lista y en Anterior / Siguiente (nombre de su archivo de textos).
     Una ficha que no esté aquí sale al final. */
  orden: [
    "arduino-switch-case", "sensor-temperatura"
  ]
});

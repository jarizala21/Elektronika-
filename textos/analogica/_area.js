/* ÁREA: ANALÓGICA  ·  simulaciones/analogica/
   Cambia solo lo que hay entre comillas "…". Si necesitas comillas dentro de un texto, usa «».
   Cada ficha de esta área tiene su propio archivo de textos en esta carpeta. */
area({
  imagen: "imagenes/area-analogica.webp",   // foto del botón del área (con fondo transparente)
  icono: "resistencia",   // se usa si no hay foto
  es: { nombre: "Analógica",
        descripcion: "Componentes, circuitos básicos y medida de señales." },
  eu: { nombre: "Analogikoa",
        descripcion: "Osagaiak, oinarrizko zirkuituak eta seinaleen neurketa." },

  /* Nombre de cada tema en euskera */
  temas_eu: {
    "Resistencias": "Erresistentziak",
    "Condensadores y bobinas": "Kondentsadoreak eta bobinak",
    "Diodos": "Diodoak",
    "Transistores": "Transistoreak",
    "Medida y señales": "Neurketa eta seinaleak"
  },

  /* Orden de las fichas en la lista y en Anterior / Siguiente (nombre de su archivo de textos).
     Una ficha que no esté aquí sale al final. */
  orden: [
    "codigo-colores", "ley-ohm", "serie-paralelo", "divisor-tension", "resistencias-variables",   // Resistencias
    "carga-rc", "tipos-condensadores", "carga-rl",   // Condensadores y bobinas
    "diodo-polarizacion", "led", "rectificador-media-onda", "puente-graetz", "zener",   // Diodos
    "bjt-interruptor", "curvas-bjt", "mosfet-motor", "pwm-motor",   // Transistores
    "polimetro", "osciloscopio", "generador-senales", "fuente-alimentacion"   // Medida y señales
  ]
});

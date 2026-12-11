/* HISTORIAL DE VERSIONES (en la app: portada → «Novedades»)
   La PRIMERA versión de la lista es la actual: su número es el que sale en la portada.
   Para publicar una versión nueva: copia un bloque { … }, ponlo el primero de la lista
   y cambia el número, la fecha y las novedades, en castellano (es) y en euskera (eu).
   Números: 0.3, 0.4… para cada publicación con novedades; 1.0 cuando la app esté completa.
   Cambia solo lo que hay entre comillas "…". Si necesitas comillas dentro de un texto, usa «». */
versiones([
  { version: "0.2",
    fecha: "11/12/2026",
    es: [
      "Número de versión en la portada y esta pantalla de novedades.",
      "Mejoras internas para mantener los textos de la app más fácilmente."
    ],
    eu: [
      "Bertsio-zenbakia azalean eta berrikuntzen pantaila hau.",
      "Barne-hobekuntzak, aplikazioaren testuak errazago mantentzeko."
    ] },

  { version: "0.1",
    fecha: "12/11/2026",
    es: [
      "Primera versión: la app se instala en el móvil y funciona sin internet.",
      "Portada y menús en euskera y castellano.",
      "Áreas de Analógica, Digital y FPGA, Microprogramables, Industrial y PLC, y Voz y datos.",
      "Formulario para avisar de errores y pedir temas nuevos."
    ],
    eu: [
      "Lehen bertsioa: aplikazioa mugikorrean instalatzen da eta internetik gabe dabil.",
      "Azala eta menuak euskaraz eta gaztelaniaz.",
      "Analogikoa, Digitala eta FPGA, Mikroprogramagarriak, Industriala eta PLCa, eta Ahotsa eta datuak arloak.",
      "Akatsen berri emateko eta gai berriak eskatzeko formularioa."
    ] }
]);

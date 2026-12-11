"""Une los textos de la carpeta textos/ en catalogo.js, que es el archivo que lee la app.

Uso (desde la carpeta de la app):   python herramientas/textos.py
Al publicar en GitHub se ejecuta solo, así que normalmente no hace falta.

Qué hay en textos/
  _app.js                textos generales (menús, visor, buscador, avisos) y orden de las áreas
  _versiones.js          historial de versiones (la primera es la actual y sale en la portada)
  <área>/_area.js        nombre, frase, foto, apartados y orden de las fichas de un área
  <área>/<ficha>.js      título y descripción de una ficha (castellano y euskera)

Si un archivo tiene un error (falta una coma, unas comillas sin cerrar…), dice en qué
archivo y en qué línea, y NO cambia catalogo.js. Así, al publicar, la app no se rompe:
la publicación se para y sigue en línea la versión anterior.
"""
import json
import os
import re
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEXTOS = os.path.join(RAIZ, "textos")
SIMULACIONES = os.path.join(RAIZ, "simulaciones")
SALIDA = os.path.join(RAIZ, "catalogo.js")

errores = []   # impiden crear catalogo.js
avisos = []    # se crea igual, pero conviene revisarlos


# ====================================================================
#  1. LEER UN ARCHIVO DE TEXTOS
#  Cada archivo es una llamada como  elemento({ ... });  con un objeto
#  de JavaScript dentro: claves, textos entre comillas, listas [ ... ],
#  true / false y comentarios. Aquí se lee ese objeto sin ejecutar nada.
# ====================================================================
class ErrorTexto(Exception):
    def __init__(self, linea, mensaje):
        super().__init__(mensaje)
        self.linea = linea


# Trozos que puede haber en un archivo (en este orden se prueban)
PIEZA = re.compile(r'''
    (?P<espacio>\s+)
  | (?P<com1>//[^\n]*)
  | (?P<com2>/\*.*?\*/)
  | (?P<texto>"(?:[^"\\\n]|\\.)*"|'(?:[^'\\\n]|\\.)*')
  | (?P<numero>-?\d+(?:\.\d+)?)
  | (?P<palabra>[A-Za-z_$][\w$]*)
  | (?P<signo>[{}\[\]:,;()])
''', re.S | re.X)


def trocear(fuente):
    """Convierte el texto del archivo en una lista de piezas (tipo, valor, línea)."""
    piezas, pos = [], 0
    while pos < len(fuente):
        m = PIEZA.match(fuente, pos)
        linea = fuente.count("\n", 0, pos) + 1
        if not m:
            c = fuente[pos]
            if c in "\"'":
                raise ErrorTexto(linea, "hay unas comillas sin cerrar.")
            if fuente.startswith("/*", pos):
                raise ErrorTexto(linea, "hay un comentario /* sin cerrar con */.")
            raise ErrorTexto(linea, f"no entiendo el carácter «{c}».")
        if m.lastgroup not in ("espacio", "com1", "com2"):
            piezas.append((m.lastgroup, m.group(), linea))
        pos = m.end()
    piezas.append(("fin", "", fuente.count("\n") + 1))
    return piezas


def cadena(crudo):
    """Quita las comillas a un texto y resuelve \\n, \\" …"""
    if crudo[0] == "'":
        crudo = '"' + crudo[1:-1].replace("\\'", "'").replace('"', '\\"') + '"'
    return json.loads(crudo)


class Lector:
    def __init__(self, piezas):
        self.p, self.i = piezas, 0

    def ver(self):
        return self.p[self.i]

    def tomar(self, esperado=None):
        tipo, valor, linea = self.p[self.i]
        if esperado is not None and valor != esperado:
            hay = f"«{valor}»" if valor else "el final del archivo"
            raise ErrorTexto(linea, f"esperaba «{esperado}» y hay {hay}. Revisa comas, comillas y llaves.")
        self.i += 1
        return tipo, valor, linea

    def valor(self):
        tipo, v, linea = self.ver()
        if v == "{":
            return self.objeto()
        if v == "[":
            return self.lista()
        self.tomar()
        if tipo == "texto":
            return cadena(v)
        if tipo == "numero":
            return float(v) if "." in v else int(v)
        if v in ("true", "false"):
            return v == "true"
        if v == "null":
            return None
        hay = f"«{v}»" if v else "el final del archivo"
        raise ErrorTexto(linea, f"esperaba un texto entre comillas y hay {hay}.")

    def separador(self, cierre):
        """Después de cada valor tiene que venir una coma o el cierre."""
        tipo, v, linea = self.ver()
        if v == ",":
            self.tomar()
        elif v != cierre:
            hay = f"«{v}»" if v else "el final del archivo"
            raise ErrorTexto(linea, f"falta una coma (o sobran unas comillas) antes de {hay}.")

    def objeto(self):
        self.tomar("{")
        d = {}
        while self.ver()[1] != "}":
            tipo, v, linea = self.tomar()
            if tipo not in ("palabra", "texto"):
                hay = f"«{v}»" if v else "el final del archivo"
                raise ErrorTexto(linea, f"esperaba un nombre de campo y hay {hay}.")
            clave = cadena(v) if tipo == "texto" else v
            self.tomar(":")
            d[clave] = self.valor()
            self.separador("}")
        self.tomar("}")
        return d

    def lista(self):
        self.tomar("[")
        lista = []
        while self.ver()[1] != "]":
            lista.append(self.valor())
            self.separador("]")
        self.tomar("]")
        return lista


def leer(ruta, funcion, clase=dict):
    """Lee un archivo de textos que debe ser  funcion({ ... });  (o  funcion([ ... ]);  si
    clase es list) y devuelve lo que hay dentro."""
    rel = os.path.relpath(ruta, RAIZ).replace("\\", "/")
    try:
        with open(ruta, encoding="utf-8-sig") as f:   # -sig: admite archivos guardados con BOM
            lec = Lector(trocear(f.read()))
        tipo, v, linea = lec.tomar()
        if v != funcion:
            raise ErrorTexto(linea, f"el archivo tiene que empezar por  {funcion}({{  (después del comentario).")
        lec.tomar("(")
        datos = lec.valor()
        lec.tomar(")")
        if lec.ver()[1] == ";":
            lec.tomar()
        if lec.ver()[0] != "fin":
            raise ErrorTexto(lec.ver()[2], "sobra algo después de  });")
        if not isinstance(datos, clase):
            dentro = "{ … }" if clase is dict else "[ … ]"
            raise ErrorTexto(1, f"dentro de {funcion}( … ) tiene que haber un {dentro}.")
        return datos
    except ErrorTexto as e:
        errores.append(f"{rel}, línea {e.linea}: {e}")
    except UnicodeDecodeError:
        errores.append(f"{rel}: no está guardado en UTF-8 (en el Bloc de notas: Guardar como → Codificación UTF-8).")
    return None


# ====================================================================
#  2. CONSTRUIR EL CATÁLOGO
# ====================================================================
def separar_idiomas(d, ruta=""):
    """{ elige: { es: "…", eu: "…" } }  →  ({ elige: "…" }, { elige: "…" })"""
    es, eu = {}, {}
    for k, v in d.items():
        if isinstance(v, dict) and set(v) <= {"es", "eu"}:
            if "es" not in v:
                avisos.append(f"textos/_app.js: «{ruta}{k}» no tiene texto en castellano.")
            if "eu" not in v:
                avisos.append(f"textos/_app.js: «{ruta}{k}» no tiene texto en euskera (saldrá en castellano).")
            es[k] = v.get("es", v.get("eu", ""))
            eu[k] = v.get("eu", v.get("es", ""))
        elif isinstance(v, dict):
            es[k], eu[k] = separar_idiomas(v, f"{ruta}{k}.")
        else:
            es[k] = eu[k] = v
    return es, eu


def sin_vacios(d):
    """Quita los campos que no se han puesto, para que el catálogo quede limpio."""
    return {k: v for k, v in d.items() if v is not None}


def construir():
    # --- textos generales y orden de las áreas
    app = leer(os.path.join(TEXTOS, "_app.js"), "app") or {}
    textos_es, textos_eu = separar_idiomas(app.get("textos", {}))

    carpetas = sorted(d for d in os.listdir(TEXTOS) if os.path.isdir(os.path.join(TEXTOS, d)))
    orden_areas = [c for c in app.get("areas", []) if c in carpetas]
    for c in app.get("areas", []):
        if c not in carpetas:
            avisos.append(f"textos/_app.js: en «areas» está «{c}», pero no existe la carpeta textos/{c}/.")
    orden_areas += [c for c in carpetas if c not in orden_areas]

    secciones, ids = [], {}
    for c in orden_areas:
        dir_area = os.path.join(TEXTOS, c)
        ruta_area = os.path.join(dir_area, "_area.js")
        if os.path.exists(ruta_area):
            area = leer(ruta_area, "area") or {}
        else:
            area = {}
            avisos.append(f"textos/{c}/: falta _area.js (el área saldrá con el nombre de la carpeta).")
        if not os.path.isdir(os.path.join(SIMULACIONES, c)):
            avisos.append(f"textos/{c}/: no existe la carpeta simulaciones/{c}/.")

        # --- fichas del área
        fichas = {}
        for f in sorted(os.listdir(dir_area)):
            if not f.endswith(".js") or f == "_area.js":
                continue
            nombre = f[:-3]
            datos = leer(os.path.join(dir_area, f), "elemento")
            if datos is None:
                continue
            es, eu = datos.get("es", {}), datos.get("eu", {})
            archivo = datos.get("archivo", nombre + ".html")
            sim = sin_vacios({
                "archivo": archivo,
                "id": datos.get("id", nombre),
                "tema": datos.get("tema"),
                "icono": datos.get("icono"),
                "titulo": es.get("titulo"),
                "descripcion": es.get("descripcion"),
                "eu": sin_vacios({"titulo": eu.get("titulo"), "descripcion": eu.get("descripcion")}),
                "oculta": True if datos.get("oculta") else None,
                "miniatura": datos.get("miniatura"),
            })
            rel = f"textos/{c}/{f}"
            if not os.path.exists(os.path.join(SIMULACIONES, c, archivo)):
                avisos.append(f"{rel}: no existe la ficha simulaciones/{c}/{archivo}.")
            if not es.get("titulo"):
                avisos.append(f"{rel}: no tiene título en castellano.")
            if not eu.get("titulo"):
                avisos.append(f"{rel}: no tiene título en euskera (saldrá en castellano).")
            if sim["id"] in ids:
                avisos.append(f"{rel}: el id «{sim['id']}» ya lo usa {ids[sim['id']]}.")
            ids[sim["id"]] = rel
            fichas[nombre] = sim

        # --- orden de las fichas
        orden = []
        for n in area.get("orden", []):
            if n in fichas and n not in orden:
                orden.append(n)
            elif n not in fichas:
                avisos.append(f"textos/{c}/_area.js: en «orden» está «{n}», pero no existe textos/{c}/{n}.js.")
        orden += [n for n in fichas if n not in orden]

        # --- apartados del submenú
        submenu = None
        if "submenu" in area:
            submenu = []
            for m in area["submenu"]:
                es_m, eu_m = m.get("es", {}), m.get("eu", {})
                submenu.append(sin_vacios({
                    "id": m.get("id"), "tema": m.get("tema"), "imagen": m.get("imagen"), "icono": m.get("icono"),
                    "descripcion": es_m.get("descripcion"),
                    "eu": sin_vacios({"nombre": eu_m.get("nombre"), "descripcion": eu_m.get("descripcion")}),
                }))
            temas = {m.get("tema") for m in submenu}
            for n in orden:
                s = fichas[n]
                if not s.get("oculta") and s.get("tema") not in temas:
                    avisos.append(f"textos/{c}/{n}.js: su tema «{s.get('tema', '')}» no es ningún apartado del submenú (saldrá en «Otros»).")

        es_a, eu_a = area.get("es", {}), area.get("eu", {})
        secciones.append(sin_vacios({
            "carpeta": c,
            "nombre": es_a.get("nombre"),
            "descripcion": es_a.get("descripcion"),
            "imagen": area.get("imagen"),
            "icono": area.get("icono"),
            "eu": sin_vacios({"nombre": eu_a.get("nombre"), "descripcion": eu_a.get("descripcion")}),
            "temas_eu": area.get("temas_eu"),
            "submenu": submenu,
            "simulaciones": [fichas[n] for n in orden],
        }))

        # Fichas sin archivo de textos: salen igual, con el título de su .html
        dir_sim = os.path.join(SIMULACIONES, c)
        if os.path.isdir(dir_sim):
            con_textos = {s["archivo"] for s in fichas.values()}
            for h in sorted(os.listdir(dir_sim)):
                if h.endswith(".html") and h not in con_textos:
                    avisos.append(f"simulaciones/{c}/{h}: no tiene archivo de textos (saldrá con el título de su .html).")

    # --- historial de versiones (la primera de la lista es la actual)
    versiones = []
    ruta_ver = os.path.join(TEXTOS, "_versiones.js")
    if os.path.exists(ruta_ver):
        for i, v in enumerate(leer(ruta_ver, "versiones", list) or []):
            num = v.get("version") if isinstance(v, dict) else None
            if not num:
                avisos.append(f"textos/_versiones.js: el bloque {i + 1} no tiene «version» (no se muestra).")
                continue
            if not v.get("eu"):
                avisos.append(f"textos/_versiones.js: la versión {num} no tiene novedades en euskera (saldrán en castellano).")
            versiones.append(sin_vacios({"version": str(num), "fecha": v.get("fecha"),
                                         "es": v.get("es", []), "eu": v.get("eu") or v.get("es", [])}))
    else:
        avisos.append("textos/_versiones.js: no existe (la portada no mostrará el número de versión).")

    return {
        "versiones": versiones,
        "avisos": {"clave": app.get("avisos_clave", "")},
        "textos": {"es": textos_es, "eu": textos_eu},
        "catalogo": {"secciones": secciones},
    }


def js(valor):
    return json.dumps(valor, ensure_ascii=False, indent=2)


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except AttributeError:
        pass
    if not os.path.isdir(TEXTOS):
        print("No encuentro la carpeta textos/.")
        return 1
    datos = construir()
    for a in avisos:
        print("Aviso:", a)
    if errores:
        print()
        for e in errores:
            print("ERROR:", e)
        print(f"\nNo se ha creado catalogo.js: corrige {'el error' if len(errores) == 1 else f'los {len(errores)} errores'} de arriba.")
        return 1
    contenido = (
        "/* ARCHIVO CREADO AUTOMÁTICAMENTE: NO LO EDITES (los cambios se perderían).\n"
        "   Para cambiar un texto, edita la carpeta textos/. Este archivo se vuelve a crear\n"
        "   solo al publicar, o a mano con:  python herramientas/textos.py */\n"
        f"var AVISOS = {js(datos['avisos'])};\n\n"
        f"self.TEXTOS_APP = {js(datos['textos'])};\n\n"
        f"self.CATALOGO = {js(datos['catalogo'])};\n\n"
        f"self.VERSIONES = {js(datos['versiones'])};\n"
    )
    with open(SALIDA, "w", encoding="utf-8", newline="\n") as f:
        f.write(contenido)
    secs = datos["catalogo"]["secciones"]
    n = sum(len(s["simulaciones"]) for s in secs)
    ver = datos["versiones"][0]["version"] if datos["versiones"] else "sin número"
    print(f"catalogo.js creado: versión {ver}, {len(secs)} áreas y {n} fichas.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

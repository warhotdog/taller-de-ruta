#!/usr/bin/env python3
"""
Llena la planilla de publicacion masiva de Mercado Libre con los 17 productos.

La planilla de ML trae una hoja por categoria. Cada hoja tiene un numero distinto
de columnas y SOLO unas son obligatorias; ademas, muchas columnas tienen listas
desplegables y ML rechaza cualquier valor que no este en la lista.

Por eso:
  1. las columnas se localizan POR NOMBRE DE ENCABEZADO (normalizado, sin
     acentos), no por letra;
  2. cada valor escrito se valida contra la lista desplegable de esa columna y
     se reporta si no coincide;
  3. las columnas de FORMULA que ML calcula solo (Cargo por venta, BUYBOX_FORMULA)
     no se tocan; la de Fotos si, porque ahi van nuestras URLs.

Uso:
  python tools/llenar-planilla-ml.py <plantilla.xlsx> <salida.xlsx>
"""
import io
import json
import os
import re
import sys

import openpyxl
from openpyxl.utils import get_column_letter, column_index_from_string

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# el script vive en tools/ (workspace) o en scripts/mercadolibre/ (repo);
# listing.json esta junto al script en el repo y dos niveles arriba en tools/
for _cand in (os.path.dirname(os.path.abspath(__file__)), BASE):
    if os.path.exists(os.path.join(_cand, "mercadolibre", "listing.json")):
        BASE = _cand
        break
LISTING = os.path.join(BASE, "mercadolibre", "listing.json")
FOTOS_BASE = "https://store-lake-iota.vercel.app/mercadolibre/fotos"

MARCA = "Taller de Ruta"
SIN_CODIGO = "El producto no tiene c\u00f3digo registrado"

# --------------------------------------------------------------------------
# Utilidades
# --------------------------------------------------------------------------


def norm(s):
    s = (s or "")
    s = re.sub(r"\s+", " ", str(s)).strip().lower()
    s = s.replace("\u00ed", "i").replace("\u00e1", "a").replace("\u00e9", "e")
    s = s.replace("\u00f3", "o").replace("\u00fa", "u")
    return s


def deac(s):
    import unicodedata
    return "".join(c for c in unicodedata.normalize("NFD", str(s or ""))
                   if unicodedata.category(c) != "Mn")


def key(s):
    return re.sub(r"\s+", " ", deac(s)).strip().lower()


# --------------------------------------------------------------------------
# Limpieza de descripciones (ML prohibe datos de contacto)
# --------------------------------------------------------------------------

RE_CORTA = [
    # ultima linea de envio con invitacion a WhatsApp
    r"Envio a todo Mexico con guia rastreable\.?\s*Plazo de 7 a 15 dias habiles\.\s*"
    r"Producto nuevo y gen[e\u00e9]rico, sin logos de marcas registradas\.\s*"
    r"Para confirmar la medida o el color, escribenos por WhatsApp antes de comprar\.?",
    r"Para confirmar la medida o el color, escribenos por WhatsApp antes de comprar\.?",
    r",?\s*escribenos antes de comprar\.?",
    r"escribenos por WhatsApp\.?",
    r"whatsapp[: ]*\+?\s*\d[\d\s\-]{7,}\.?",
    r"[\w\.\-\+]+@[\w\-]+\.[\w\.]+",
    r"https?://\S+",
]

# sustituciones de redaccion (ML prohibe invitar a contacting por fuera de ML)
RE_PALABRA = [
    (r",\s*escribenos[^.\n]{0,60}", ""),
    (r"escribenos con la medida", "revisa las medidas antes de comprar"),
    (r"escribenos con la medida\.?", "revisa las medidas antes de comprar"),
    (r"escribenos", "consultanos"),
    (r"consultanos por WhatsApp", "consultanos"),
]

# cierre estandar con el plazo vigente de entrega
CIERRE = ("Env\u00edo a todo M\u00e9xico con gu\u00eda rastreable. "
          "Plazo de entrega de 8 a 18 d\u00edas h\u00e1biles. "
          "Producto nuevo y gen\u00e9rico, sin logos de marcas registradas.")


def limpiar(desc):
    t = desc.replace("\r\n", "\n")
    for pat in RE_CORTA:
        t = re.sub(pat, " ", t, flags=re.IGNORECASE)
    for pat, rep in RE_PALABRA:
        t = re.sub(pat, rep, t, flags=re.IGNORECASE)
    # plazo real de entrega vigente (8-18 dias habiles)
    t = re.sub(r"Plazo de 7 a 15 d[ií]as h[aá]biles\.?",
               "Plazo de entrega de 8 a 18 d\u00edas h\u00e1biles.", t)
    t = re.sub(r"Envio a todo Mexico con guia rastreable\.\s*",
               "Env\u00edo a todo M\u00e9xico con gu\u00eda rastreable. ", t)
    # colapso de espacios y lineas en blanco
    t = re.sub(r"[ \t]+", " ", t)
    t = re.sub(r"\n{3,}", "\n\n", t)
    t = re.sub(r",\s*\n", "\n", t)          # coma huerfana al final de la frase
    t = re.sub(r"\n\s*-\s*\n", "\n", t)
    t = re.sub(r"^\s+", "", t)
    t = re.sub(r"\s+$", "", t)
    # cierre con envio y plazo (el que venia con la plantilla ya se elimino)
    if "8 a 18 d" not in t:
        t = t.rstrip() + "\n\n" + CIERRE
    return t


# --------------------------------------------------------------------------
# Productos: hoja + atributos especificos por categoria
# --------------------------------------------------------------------------
# attrs: clave = encabezado normalizado de la columna (prefijo accepted)
PRODUCTOS = {
    "kit-soporte-celular-moto-antivibracion-360": {
        "hoja": "Soportes para Celulares",
        "titulo": "Kit Soporte Celular Moto Antivibraci\u00f3n 360 Taller de Ruta",
        "color": "Negro",
        "attrs": {"material": "Pl\u00e1stico", "ajustable": "S\u00ed"},
    },
    "soporte-celular-moto-impermeable-espejo": {
        "hoja": "Soportes para Celulares",
        "titulo": "Soporte Celular Moto Impermeable con Espejo Taller de Ruta",
        "color": "Negro",
        "attrs": {"material": "Pl\u00e1stico", "ajustable": "S\u00ed"},
    },
    "punos-moto-universales-22-25mm": {
        "hoja": "Pu\u00f1os",
        "titulo": "Pun\u00f3s Universales para Moto 22-25 mm Taller de Ruta",
        "color": "Negro",
        "attrs": {
            "material": "Goma",
            "largo": 13, "unidad de largo": "cm",
            "di\u00e1metro interior": 22, "unidad de di\u00e1metro interior": "mm",
            "estilo de conducci\u00f3n en moto": "Calle",
        },
    },
    "candado-disco-moto-cable-recordatorio": {
        "hoja": "Candados de Discos",
        "titulo": "Candado de Disco para Moto con Alarma Taller de Ruta",
        "color": "Negro",
        "attrs": {
            "tipo de candado": "De disco",
            "materiales": "Acero inoxidable",
            "accesorios incluidos": "Cable recordatorio",
            "tipos de cierre": "Llave",
            "alarma": "S\u00ed", "bluetooth": "No", "gps": "No", "smart": "No",
            "altura": 6, "unidad de altura": "cm",
            "ancho": 14, "unidad de ancho": "cm",
            "peso": 0.5, "unidad de peso": "kg",
        },
    },
    "cable-recordatorio-candado-moto": {
        "hoja": "De Seguridad",
        "titulo": "Cable Recordatorio para Candado de Disco Taller de Ruta",
        "color": "Naranja",
        "attrs": {
            "materiales": "Acero inoxidable",
            "accesorios incluidos": "Lazo",
            "alarma": "No", "bluetooth": "No", "gps": "No", "smart": "No",
            "altura": 3, "unidad de altura": "cm",
            "ancho": 4, "unidad de ancho": "cm",
            "peso": 0.1, "unidad de peso": "kg",
        },
    },
    "stickers-moto-genericos": {
        "hoja": "Emblemas",
        "titulo": "Pack Calcoman\u00edas para Moto y Casco Gen\u00e9ricas Taller de Ruta",
        "color": "Negro",
        "attrs": {
            "emblema para parte delantera": "No",
            "emblema para parte trasera": "No",
            "material": "Pl\u00e1stico",
        },
    },
    "stickers-reflectivos-moto-casco": {
        "hoja": "Emblemas",
        "titulo": "Calcoman\u00edas Reflectivas para Moto y Casco Taller de Ruta",
        "color": "Plateado",
        "attrs": {
            "emblema para parte delantera": "No",
            "emblema para parte trasera": "No",
            "material": "Pl\u00e1stico",
        },
    },
    "red-elastica-porta-carga-moto": {
        "hoja": "Redes Portabultos",
        "titulo": "Red El\u00e1stica para Moto con Ganchos 30x30 cm Taller de Ruta",
        "color": "Negro",
        "attrs": {},
    },
    "bolsa-herramientas-moto-compacta": {
        "hoja": "Bolsas Portaherramientas",
        "titulo": "Bolsa de Herramientas para Moto Enrollable Taller de Ruta",
        "color": "Marr\u00f3n",
        "attrs": {
            "material": "Piel",
            "cantidad de compartimentos": 3,
            "cintur\u00f3n": "S\u00ed", "clip para cintur\u00f3n": "No",
            "altura": 12, "unidad de altura": "cm",
            "ancho": 28, "unidad de ancho": "cm",
        },
    },
    "llavero-remove-before-flight": {
        "hoja": "Llaveros",
        "titulo": "Llavero de Tela para Llaves de Moto Taller de Ruta",
        "color": "Negro",
        "attrs": {
            "formato de venta": "Unidad",
            "cantidad de llaveros": 1,
            "gancho": "S\u00ed", "correa": "No",
            "altura": 10, "unidad de altura": "cm",
            "ancho": 5, "unidad de ancho": "cm",
        },
    },
    "cubre-punos-handguards-universales": {
        "hoja": "Protectores de Manos",
        "titulo": "Protector de Manos para Moto Universal Taller de Ruta",
        "color": "Negro",
        "attrs": {
            "var\u00eda por: lado": "Izquierdo/Derecho",
            "di\u00e1metro del manubrio": 22, "unidad de di\u00e1metro del manubrio": "mm",
        },
    },
    "cubre-moto-impermeable-antiviento": {
        "hoja": "Fundas para Veh\u00edculos",
        "titulo": "Cubre Moto Impermeable con Hebilla Taller de Ruta",
        "color": "Negro",
        "attrs": {
            "largo": 25, "unidad de largo": "cm",
            "ancho": 20, "unidad de ancho": "cm",
            "protecci\u00f3n uv": "S\u00ed", "a prueba de agua": "S\u00ed",
            "bolso": "No",
        },
    },
    "cubre-asiento-moto-impermeable": {
        "hoja": "Fundas para Asientos",
        "titulo": "Cubre de Asiento para Moto Impermeable Taller de Ruta",
        "color": "Negro",
        "attrs": {
            "tipo de veh\u00edculo": "Moto/Cuatriciclo",
            "material": "Cuero sint\u00e9tico",
            "apoyacabeza": "No", "juego completo": "No",
        },
    },
    "alforjas-moto-impermeables-universales-36-58l": {
        "hoja": "Alforjas",
        "titulo": "Alforjas Impermeables para Moto 36-58 L Taller de Ruta",
        "color": "Negro",
        "attrs": {
            "formato de venta": "Unidad",
            "cantidad de unidades": 2,
            "tipo de producto": "Alforja",
            "capacidad en volumen": 36, "unidad de capacidad en volumen": "L",
            "largo": 45, "unidad de largo": "cm",
            "ancho": 35, "unidad de ancho": "cm",
            "altura": 25, "unidad de altura": "cm",
            "peso": 3, "unidad de peso": "kg",
            "materiales": "Nailon",
            "lados": "Derecho",
            "tipos de cierre": "Correa",
            "impermeable": "S\u00ed",
            "accesorios": "S\u00ed",
            "accesorios incluidos": "Fundas impermeables",
        },
    },
    "mochila-impermeable-moto-diaria": {
        "hoja": "Mochilas",
        "titulo": "Mochila Impermeable para Moto 25 L Taller de Ruta",
        "color": "Negro",
        "attrs": {
            "var\u00eda por: dise\u00f1o de la tela": "Liso",
            "tipo de mochila": "Urbana",
            "capacidad de la mochila": 25, "unidad de capacidad de la mochila": "L",
            "altura": 50, "unidad de altura": "cm",
            "ancho": 32, "unidad de ancho": "cm",
            "profundidad": 18, "unidad de profundidad": "cm",
            "peso": 0.9, "unidad de peso": "kg",
            "g\u00e9nero": "Sin g\u00e9nero",
            "materiales": "Nailon",
            "tipos de cierre": "Cremallera",
            "compartimento para laptop": "No",
            "materiales reciclados": "No",
            "ruedas": "No",
            "mecanismo antirrobo": "No",
            "puerto usb": "No",
            "salida para auriculares": "No",
            "correa abdominal": "No",
            "correa de pecho": "No",
            "correa para equipaje": "No",
            "protecci\u00f3n lumbar": "No",
            "bolsillo para botella": "S\u00ed",
            "a prueba de agua": "S\u00ed",
            "reforzada": "S\u00ed",
            "cantidad de bolsillos": 4,
        },
    },
    "bolsa-pierna-impermeable-motociclista": {
        "hoja": "Mochilas",
        "titulo": "Bolsa Impermeable para la Pierna de Moto Taller de Ruta",
        "color": "Negro",
        "attrs": {
            "var\u00eda por: dise\u00f1o de la tela": "Liso",
            "tipo de mochila": "Urbana",
            "capacidad de la mochila": 4, "unidad de capacidad de la mochila": "L",
            "altura": 25, "unidad de altura": "cm",
            "ancho": 20, "unidad de ancho": "cm",
            "profundidad": 8, "unidad de profundidad": "cm",
            "peso": 0.4, "unidad de peso": "kg",
            "g\u00e9nero": "Sin g\u00e9nero",
            "materiales": "Nailon",
            "tipos de cierre": "Cremallera",
            "a prueba de agua": "S\u00ed",
            "cantidad de bolsillos": 2,
        },
    },
}

# sku corto -> modelo unico
MODELOS = {}


# --------------------------------------------------------------------------
# Listas desplegables de la planilla
# --------------------------------------------------------------------------


def listas_por_columna(wb, ws):
    """devuelve {indice_columna: [valores validos]} leyendo la hoja 'extra info'."""
    ei = wb["extra info"]
    out = {}
    for dv in ws.data_validations.dataValidation:
        for rng in str(dv.sqref).split():
            m = re.match(r"'extra info'!\$([A-Z]+)\$(\d+):\$([A-Z]+)\$(\d+)", str(dv.formula1 or ""))
            cols = []
            if ":" in rng:
                a, b = rng.split(":")
                ca = column_index_from_string(re.match(r"([A-Z]+)", a).group(1))
                cb = column_index_from_string(re.match(r"([A-Z]+)", b).group(1))
                cols = list(range(ca, cb + 1))
            else:
                cols = [column_index_from_string(re.match(r"([A-Z]+)", rng).group(1))]
            if not m:
                continue
            c1, r1 = column_index_from_string(m.group(1)), int(m.group(2))
            c2, r2 = column_index_from_string(m.group(3)), int(m.group(4))
            vals = []
            for r in range(r1, r2 + 1):
                for c in range(c1, c2 + 1):
                    v = ei.cell(row=r, column=c).value
                    if v not in (None, ""):
                        vals.append(str(v))
            for c in cols:
                out.setdefault(c, []).extend(vals)
    return out


def encabezados(ws):
    """{nombre_normalizado: indice_columna} leyendo la fila 3."""
    cols = {}
    for c in range(1, ws.max_column + 1):
        h = ws.cell(row=3, column=c).value
        if h:
            cols.setdefault(key(h), c)
    return cols


def buscar_col(enc, nombre):
    """devuelve el indice de la columna cuyo encabezado empieza con `nombre`."""
    k = key(nombre)
    for h, c in enc.items():
        if h.startswith(k):
            return c
    return None


def primera_fila_datos(ws):
    enc = encabezados(ws)
    c = buscar_col(enc, "cantidad de caracteres")
    if c:
        for r in range(5, 14):
            v = ws.cell(row=r, column=c).value
            if isinstance(v, str) and v.startswith("="):
                return r
    return 8


# --------------------------------------------------------------------------
# Relleno
# --------------------------------------------------------------------------


def main():
    if len(sys.argv) < 3:
        print("uso: python tools/llenar-planilla-ml.py <plantilla.xlsx> <salida.xlsx>")
        return 1
    plantilla, salida = sys.argv[1], sys.argv[2]

    items = {x["sku"]: x for x in json.load(io.open(LISTING, encoding="utf-8"))}
    wb = openpyxl.load_workbook(plantilla)

    hojas_cat = [n for n in wb.sheetnames if n not in ("Ayuda", "extra info", "Legales")]
    print("pestanas de categoria:", hojas_cat)

    # agrupar productos por hoja
    por_hoja = {}
    for slug, spec in PRODUCTOS.items():
        if slug not in items:
            print("  ! no existe en listing.json:", slug)
            continue
        por_hoja.setdefault(spec["hoja"], []).append(slug)

    faltantes = [s for s in PRODUCTOS if s not in items]
    sin_hoja = [s for s, sp in PRODUCTOS.items() if sp["hoja"] not in hojas_cat]
    if sin_hoja:
        print("  ! productos cuya hoja no existe en la planilla:", sin_hoja)

    avisos = []
    resumen = []

    for hoja in hojas_cat:
        ws = wb[hoja]
        enc = encabezados(ws)
        dv = listas_por_columna(wb, ws)
        ini = primera_fila_datos(ws)
        slugs = por_hoja.get(hoja, [])

        # limpiar filas de datos: se vacian todas menos las que vamos a usar
        # (incluye la fila 7 de instrucciones de las hojas con catalogo)
        for r in range(1, ws.max_row + 1):
            if r <= 6:
                continue
            if r >= ini and r < ini + len(slugs):
                continue
            for c in range(1, ws.max_column + 1):
                celda = ws.cell(row=r, column=c)
                if celda.__class__.__name__ == "MergedCell":
                    continue  # celda combinada: su valor vive en la celda ancla
                celda.value = None
                celda.hyperlink = None

        for i, slug in enumerate(slugs):
            it = items[slug]
            spec = PRODUCTOS[slug]
            r = ini + i
            MODELOS[slug] = "TDR-%02d" % (len(MODELOS) + 1)

            # la fila de la plantilla trae valores de ejemplo ("Seleccionar",
            # "Escribe o elige un valor", textos de ayuda). ML los rechaza, asi
            # que se limpian esas celdas; se conservan los valores cortos
            # validos (unidades, "Nuevo", "$", "Clásica"...) y las FORMULAS,
            # que las calcula ML (Cargo por venta y BUYBOX_FORMULA).
            for c in range(1, ws.max_column + 1):
                celda = ws.cell(row=r, column=c)
                if celda.__class__.__name__ == "MergedCell":
                    continue
                v = celda.value
                if isinstance(v, str) and v.startswith("="):
                    continue
                texto = "" if v is None else str(v).strip()
                if celda.hyperlink is not None or texto in ("Seleccionar", "Escribe o elige un valor") \
                        or len(texto) > 20:
                    celda.value = None
                    celda.hyperlink = None

            fotos = ";".join(f"{FOTOS_BASE}/{f}" for f in it["fotos"])
            desc = limpiar(it["descripcion"])
            titulo = spec["titulo"]
            modelo = MODELOS[slug]
            sku = "TDR-" + slug.upper()[:60]
            precio = float(it["precio"])
            envio = "Ofreces env\u00edo gratis" if precio >= 999 else "A cargo del comprador"

            comun = {
                "t\u00edtulo": titulo,
                "cantidad de caracteres": len(titulo),
                "condici\u00f3n": "Nuevo",
                "c\u00f3digo universal de producto": SIN_CODIGO,
                "var\u00eda por: nombre comercial del color": spec["color"],
                "fotos": fotos,
                "sku": sku,
                "stock": it.get("stock", 10),
                "precio": f"{precio:.2f}",
                "moneda": "$",
                "descripci\u00f3n": desc,
                "tipo de publicaci\u00f3n": "Cl\u00e1sica",
                "forma de env\u00edo": "Mercado Env\u00edos",
                "costo de env\u00edo": envio,
                "retiro en persona": "No acepto",
                "tipo de garant\u00eda": "Garant\u00eda del vendedor",
                "tiempo de garant\u00eda": 3,
                "unidad de tiempo de garant\u00eda": "meses",
                "marca": MARCA,
                "modelo": modelo,
                "n\u00famero de parte": modelo,
            }
            comun.update(spec["attrs"])

            for nombre, valor in comun.items():
                c = buscar_col(enc, nombre)
                if c is None:
                    if key(nombre) in ("marca", "modelo", "n\u00famero de parte"):
                        avisos.append(f"{hoja}: no existe columna '{nombre}'")
                    continue
                # no escribir en columnas que ML calcula (formulas grises)
                v0 = ws.cell(row=ini, column=c).value
                if isinstance(v0, str) and v0.startswith("=") and key(nombre) not in (
                    "fotos", "cantidad de caracteres"):
                    continue
                validos = dv.get(c)
                if validos is not None:
                    if not any(str(valor) == v for v in validos):
                        if key(nombre) == "marca":
                            # la Marca es texto libre en ML (las listas son solo
                            # sugerencias del catalogo): se escribe igual.
                            avisos.append(
                                f"{hoja} / marca: '{valor}' fuera de la lista (texto libre, OK)")
                        else:
                            avisos.append(
                                f"{hoja} / {nombre}: '{valor}' NO esta en la lista {validos[:8]}")
                            continue
                elif key(nombre) == key("c\u00f3digo universal de producto"):
                    # sin lista desplegable, ML valida este campo como GTIN
                    # numerico de 8-14 digitos y rechaza el texto: se deja vacio
                    avisos.append(
                        f"{hoja}: 'codigo universal de producto' sin lista desplegable "
                        f"-> se deja vacio (ML solo admite 8-14 digitos)")
                    continue
                ws.cell(row=r, column=c).value = valor

            resumen.append((hoja, r, titulo, precio, spec["color"]))

    wb.save(salida)
    print(f"\nplanilla guardada: {salida}")
    print(f"productos escritos: {len(resumen)}")
    for hoja, r, t, p, c in resumen:
        print(f"  [{hoja:26}] fila {r:>3}  ${p:>8.2f}  {c:10} {t}")
    if avisos:
        print("\nAVISOS:")
        for a in avisos:
            print("  -", a)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

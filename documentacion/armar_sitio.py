"""armar_sitio.py: the documentation as a site INSIDE the laboratory's repository, Luma-Avanzada (the Capitan, 2026-12-10: "una
pagina con la documentacion de esta nueva parte para ingenieros expertos... la documentacion antigua copiala... en el
repo privado"). It is the project's own page maker (armar_paginas.py) pointed somewhere else: every document becomes
a page under sitio/p/, the old ones as they are and the new part first in the index. It does not touch
docs/ (Janax's public site), nor the map, nor the front page's data. Nothing is published by this: the pages are opened
from the folder. Run it after any change to the documentation."""
import html, os, re, shutil, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import armar_paginas as ap

SITIO = os.path.join(ap.RAIZ, "sitio")
ap.SALIDA = os.path.join(SITIO, "p")
ap.REPO = "https://github.com/nicoconvoz/Luma-Avanzada/blob/master/"
NUEVO = ("documentacion/especificacion/13-automejora.md", "documentacion/razar/automejora-codigo.md", "documentacion/razar/automejora-bitacora.md")


def main():
    todos = ap.documentos(); conjunto = set(todos); hechas = []
    for rel in todos:
        titulo, cuerpo = ap.a_html(open(os.path.join(ap.RAIZ, rel), encoding="utf-8").read(), rel, conjunto)
        destino = ap.pagina_de(rel); profundidad = destino.count("/") + 1
        ap.escribir(os.path.join(ap.SALIDA, destino), ap.envolver(titulo or rel, cuerpo, "../" * profundidad, rel))
        hechas.append((destino, titulo or rel, rel))
    nuevo = [h for r in NUEVO for h in hechas if h[2] == r]
    notas = sorted((h for h in hechas if re.match(r"release-v[\d.]+\.html$", h[0])), key=lambda h: [int(x) for x in re.findall(r"\d+", h[0])], reverse=True)
    tecnica = [h for h in hechas if h[0].startswith("especificacion/")]
    resto = [h for h in hechas if h not in notas and h not in tecnica and h not in nuevo]
    lista = lambda hs: "<ul>" + "".join('<li><a href="%s">%s</a></li>' % (d, html.escape(t)) for d, t, _ in hs) + "</ul>"
    cartel = ('<div style="border:3px solid #7b1e3a;background:#f8eef1;padding:1rem;margin:1rem 0">'
              '<strong>Luma Avanzada, el laboratorio. Lo nuevo: Luma se cambia a sí misma.</strong> Documentación técnica para ingenieros expertos de la '
              'automejora (cinco jugadas, la regla de decisión, el puente de código por dormir y renacer, formatos, lo medido y lo '
              'no medido): <a href="especificacion/13-automejora.html">capítulo 13</a>. Esta parte no está en Janax: vive en este repositorio, bajo BUSL-1.1.</div>')
    indice = ("<h1>Luma Avanzada: documentación del laboratorio</h1>\n%s\n<h2>Lo nuevo</h2>\n%s\n<h2>Documentación Técnica</h2>\n%s\n"
              "<h2>Manifiesto</h2>\n%s\n<h2>Notas de cada versión</h2>\n%s") % (cartel, lista(nuevo), lista(tecnica), lista(resto), lista(notas))
    ap.escribir(os.path.join(ap.SALIDA, "index.html"), ap.envolver("Documentación del laboratorio", indice, "../", None))
    ap.escribir(os.path.join(SITIO, "index.html"), '<!doctype html>\n<meta charset="utf-8">\n<meta http-equiv="refresh" content="0; url=p/index.html">\n<title>Luma Avanzada</title>\n<a href="p/index.html">Entrar a la documentación</a>\n')
    shutil.copy(os.path.join(ap.RAIZ, "docs", "idioma.js"), os.path.join(SITIO, "idioma.js"))
    print("%d páginas en %s" % (len(hechas) + 2, SITIO))


if __name__ == "__main__":
    sys.exit(main())

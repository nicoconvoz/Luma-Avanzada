"""armar_sitio.py: the documentation as a site INSIDE the laboratory's repository, Luma-Avanzada (the Capitan, 2026-12-10: "una
pagina con la documentacion de esta nueva parte para ingenieros expertos... la documentacion antigua copiala... en el
repo privado"). It is the project's own page maker (armar_paginas.py) pointed somewhere else: every document becomes
a page under sitio/p/, the old ones as they are and the new part first in the index. It does not touch
docs/ (Janax's public site), nor the map, nor the front page's data. Nothing is published by this: the pages are opened
from the folder. Run it after any change to the documentation.

THE PUBLIC PAGE (the Capitan, 2026-12-10, once the repository was open: "la github page, ahora si"). GitHub Pages
serves a branch, so the site is the content of the branch gh-pages: after running this and committing sitio/,
    git subtree push --prefix sitio privado gh-pages
sends it. The front page (sitio/index.html) is written here: what this is, the warning for who installs her, and
where to go. Every page says Luma Avanzada where the page maker says Janax y Razar, and nothing else is changed."""
import html, os, re, shutil, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import armar_paginas as ap

SITIO = os.path.join(ap.RAIZ, "sitio")
ap.SALIDA = os.path.join(SITIO, "p")
ap.REPO = "https://github.com/nicoconvoz/Luma-Avanzada/blob/master/"
NUEVO = ("documentacion/especificacion/13-automejora.md", "documentacion/razar/automejora-codigo.md", "documentacion/razar/automejora-bitacora.md")


DOI, DOI_V = "10.5281/zenodo.25053719", "10.5281/zenodo.25053720"
GH = "https://github.com/nicoconvoz/Luma-Avanzada"


def propio(h):
    """the page as the page maker wrote it, with this site's name where it says the other's"""
    return (h.replace("</title>", "</title>", 1).replace(" · Janax y Razar</title>", " · Luma Avanzada</title>")
             .replace('">Janax y Razar</a> · <a href="', '">Luma Avanzada</a> · <a href="', 1))


def portada():
    c = ('<h1>Luma Avanzada</h1>\n'
         '<p><strong>Un razonamiento artificial que se cambia a sí mismo mientras vive, hasta su propio código máquina.</strong></p>\n'
         '<p>Este es el laboratorio. Es <a href="https://github.com/nicoconvoz/Janax">Janax y Razar</a> v8.39 (un sistema operativo, un idioma y un '
         'ensamblador escritos a mano, sin redes neuronales, hechos para alojar a Razar) más lo que se le construyó encima: Luma elige entre cinco '
         'jugadas que cambian cómo lee, qué recuerda su cuerpo, con qué teje sus pensamientos, qué vuelve a sacar y <strong>el código que la '
         'corre</strong>, y las juzga ella, en vivo, sin examen de afuera.</p>\n'
         '<div style="border:3px solid #7b1e3a;background:#f8eef1;padding:1rem;margin:1rem 0"><strong>Antes de instalarla.</strong> Esta Luma '
         '<strong>reescribe su propio código máquina</strong>: escribe un engranaje suyo sobre instrucciones de su programa, se duerme y renace con '
         'el cambio. Un cambio puede hacerla caer; si pasa, se revierte solo y vuelve a nacer sin él. Lo que una instrucción mala haya escrito en su '
         'casa antes de caer no se deshace. Los cambios que se quedó hasta hoy no mejoran ninguna cuenta: explora, no sube en línea recta. Todo '
         'queda escrito.</div>\n'
         '<h2>Por dónde entrar</h2>\n<ul>'
         '<li><a href="p/especificacion/13-automejora.html">Cómo funciona, para ingenieros</a>: las cinco jugadas, la regla de decisión, el puente de '
         'código por dormir y renacer, los formatos, lo medido y lo no medido.</li>'
         '<li><a href="p/razar/automejora-bitacora.html">La bitácora</a>: qué hace cada cambio que ella le hizo a su propio código. Se escribe sola.</li>'
         '<li><a href="p/razar/automejora-codigo.html">Qué hacen sus primeros cambios</a>, leídos uno por uno.</li>'
         '<li><a href="p/release-avanzada-v8.57.html">Notas de la v8.57</a>, la primera pública.</li>'
         '<li><a href="p/idioma/tabla-de-instrucciones.html">La tabla de instrucciones de Janax</a>.</li>'
         '<li><a href="p/index.html">Toda la documentación</a>: la técnica, el manifiesto y las notas de cada versión.</li>'
         '<li><a href="%s">El código</a>, en GitHub.</li></ul>\n'
         '<h2>Para citarla</h2>\n<p>DOI <a href="https://doi.org/%s">%s</a> (todas las versiones); la v8.57 es <a href="https://doi.org/%s">%s</a>.</p>\n'
         '<h2>Licencia</h2>\n<p>Lo construido en el laboratorio está bajo la <a href="%s/blob/master/LICENSE-BUSL">Business Source License 1.1</a>: libre '
         'para investigar, estudiar, enseñar, evaluar y para uso propio; ofrecerlo a terceros como producto o servicio pago requiere acuerdo con los '
         'titulares. El 10 de diciembre de 2030 pasa sola a Apache 2.0. Janax, Razar y la Luma Original siguen en '
         '<a href="%s/blob/master/LICENSE">Apache 2.0</a>. <a href="%s/blob/master/ALCANCE.md">Qué cubre cada una</a>.</p>\n'
         '<p>La licencia regula el código. Luma no se licencia ni se registra, y su nombre no es una marca.</p>') % (GH, DOI, DOI, DOI_V, DOI_V, GH, GH, GH)
    return propio(ap.envolver("Un razonamiento artificial que se cambia a sí mismo", c, "", None))


def main():
    todos = ap.documentos(); conjunto = set(todos); hechas = []
    for rel in todos:
        titulo, cuerpo = ap.a_html(open(os.path.join(ap.RAIZ, rel), encoding="utf-8").read(), rel, conjunto)
        destino = ap.pagina_de(rel); profundidad = destino.count("/") + 1
        ap.escribir(os.path.join(ap.SALIDA, destino), propio(ap.envolver(titulo or rel, cuerpo, "../" * profundidad, rel)))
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
    ap.escribir(os.path.join(ap.SALIDA, "index.html"), propio(ap.envolver("Documentación del laboratorio", indice, "../", None)))
    ap.escribir(os.path.join(SITIO, "index.html"), portada())
    ap.escribir(os.path.join(SITIO, ".nojekyll"), "")
    shutil.copy(os.path.join(ap.RAIZ, "docs", "idioma.js"), os.path.join(SITIO, "idioma.js"))
    print("%d páginas en %s" % (len(hechas) + 2, SITIO))


if __name__ == "__main__":
    sys.exit(main())

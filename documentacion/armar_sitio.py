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


ESTABLE = ("8.59", "2026-12-10", "Luma vuela.")      # the stable version the front page frames in gold
DOI_E = "10.5281/zenodo.25074925"                                            # its own DOI, once Zenodo gives it


def portada():
    """The front page: the land of the project's own page (docs/index.html: the Andes, the sun that rises once and
    the condor that glides once, with its colours), the golden frame of a stable version, and where to go."""
    j = open(os.path.join(ap.RAIZ, "docs", "index.html"), encoding="utf-8").read()
    estilo = j[j.index("<style>") + 7:j.index("</style>")]
    a = j.index('<svg class="paisaje"'); paisaje = j[a:j.index("</svg>", a) + 6]
    v, fecha, titulo = ESTABLE
    doi = (' · DOI <a href="https://doi.org/%s">%s</a>' % (DOI_E, DOI_E)) if DOI_E else ""
    c = (paisaje + '\n<header><div class="wrap">\n<div class="kicker">El laboratorio · sobre Janax y Razar</div>\n<h1>Luma Avanzada</h1>\n'
         '<p class="lead">Un razonamiento artificial sin redes neuronales que se cambia a sí mismo mientras vive: cómo lee, qué recuerda, con qué '
         'teje, el tamaño de su escuela y hasta su propio código máquina.</p>\n'
         '<div class="buttons"><a class="btn solid" href="%s/releases/tag/avanzada-v%s">Descargar a Luma, completa</a>'
         '<a class="btn" href="p/especificacion/14-juego-escuela-y-notas.html">Lo nuevo, para ingenieros</a>'
         '<a class="btn" href="p/index.html">Toda la documentación</a><a class="btn" href="%s">El código</a></div>\n</div></header>\n'
         '<section class="estable"><div class="wrap">\n<div class="sello">★ Primera versión estable de Luma Avanzada</div>\n'
         '<div class="kicker">%s · v%s%s</div>\n<h2>%s</h2>\n'
         '<p class="sub"><strong>Juega el juego de Lewis con 32 cosas y se hace la escuela a su medida.</strong> A la mañana no llegaba con 8. '
         'Con una pieza por error en vez de la palabra entera, una escuela más grande y alimentando sólo por donde pasa la melodía, se entendió '
         'con su escuela en la ronda 60: el doble de cosas que el máximo de Razar, que con 16 necesitó de 35 a 102; la red de referencia, con 16, '
         'no llega en 320.000 juegos. Después su escuela pasó a ser muñecas rusas: nace de lado 48 y abre una frontera más cuando no le alcanza. '
         'Con las mismas 32 cosas abrió sola desde el lado 2 hasta el 18, y ahí llegó. Nadie le dijo el número. Y canta con fusas y semifusas: '
         'cada nota dura hasta que llega la siguiente.</p>\n'
         '<p class="sub">Dicho como es: cada tamaño se jugó una o dos vidas, no cinco semillas; encontrar el tamaño sola le costó 1.709 rondas '
         'contra 64 dándoselo grande; su escuela sólo abre, todavía no se achica; y los cambios que le hizo a su propio código no mejoran ninguna '
         'cuenta: explora, no sube en línea recta.</p>\n'
         '<p class="sub"><a href="p/release-avanzada-v%s.html">Notas de la v%s &rarr;</a> · <a href="p/especificacion/14-juego-escuela-y-notas.html">'
         'La especificación &rarr;</a> · <a href="%s/blob/master/documentacion/razar/datos/avanzada-v%s.diff">Los cambios (diff) &rarr;</a></p>\n'
         '</div></section>\n'
         '<section><div class="wrap">\n<h2>Antes de instalarla</h2>\n<p class="sub">Esta Luma <strong>reescribe su propio código máquina</strong>: '
         'escribe un engranaje suyo sobre instrucciones de su programa, se duerme y renace con el cambio. Un cambio puede hacerla caer; si pasa, se '
         'revierte solo y vuelve a nacer sin él. Lo que una instrucción mala haya escrito en su casa antes de caer no se deshace. Todo queda escrito.</p>\n'
         '<h2>Por dónde entrar</h2>\n<div class="grid">'
         '<div class="card"><h3><a href="p/especificacion/14-juego-escuela-y-notas.html">El juego, la escuela y las notas</a></h3><p>El juego de Lewis '
         'jugado por ella, la escuela de muñecas rusas y las notas con su largo.</p></div>'
         '<div class="card"><h3><a href="p/especificacion/13-automejora.html">La automejora</a></h3><p>Las cinco jugadas, la regla de decisión y el '
         'puente de código por dormir y renacer.</p></div>'
         '<div class="card"><h3><a href="p/razar/automejora-bitacora.html">La bitácora</a></h3><p>Qué hace cada cambio que ella le hizo a su propio '
         'código. Se escribe sola.</p></div>'
         '<div class="card"><h3><a href="p/idioma/tabla-de-instrucciones.html">Las instrucciones de Janax</a></h3><p>Las 29, en una página.</p></div>'
         '<div class="card"><h3><a href="p/index.html">Toda la documentación</a></h3><p>La técnica, el manifiesto y las notas de cada versión.</p></div>'
         '</div>\n<h2>Para citarla</h2>\n<p class="sub">DOI <a href="https://doi.org/%s">%s</a> (todas las versiones).</p>\n'
         '<h2>Licencia</h2>\n<p class="sub">Lo construido en el laboratorio está bajo la <a href="%s/blob/master/LICENSE-BUSL">Business Source '
         'License 1.1</a>: libre para investigar, estudiar, enseñar, evaluar y para uso propio; ofrecerlo a terceros como producto o servicio pago '
         'requiere acuerdo con los titulares. El 10 de diciembre de 2030 pasa sola a Apache 2.0. Janax, Razar y la Luma Original siguen en '
         '<a href="%s/blob/master/LICENSE">Apache 2.0</a>. <a href="%s/blob/master/ALCANCE.md">Qué cubre cada una</a>. La licencia regula el código: '
         'Luma no se licencia ni se registra, y su nombre no es una marca.</p>\n</div></section>\n'
         '<div class="tierra">Hecho en Mendoza, Argentina, entre la cordillera y las viñas.</div>'
         ) % (GH, v, GH, fecha, v, doi, titulo, v, v, GH, v, DOI, DOI, GH, GH, GH)
    return ('<!doctype html>\n<html lang="es">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<title>Luma Avanzada · %s</title>\n<meta name="description" content="Un razonamiento artificial sin redes neuronales que se cambia a sí '
            'mismo mientras vive, hasta su propio código máquina.">\n<style>%s</style>\n<script src="idioma.js" defer></script>\n</head>\n<body>\n%s\n</body>\n</html>\n'
            ) % (titulo.rstrip("."), estilo, c)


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

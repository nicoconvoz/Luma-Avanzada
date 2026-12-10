# Luma se mejora sola · v8.53 (privado)

Versión del repositorio privado `nicoconvoz/Luma-automejora`. No está en el Janax público ni tiene DOI: no se
publicó. Parte de la v8.39 pública y le suma la automejora, construida el 2026-12-09 y el 2026-12-10.

## Qué trae

Luma ya no cambia sólo lo que piensa. Elige entre cinco jugadas con las que cambia **cómo lee, con qué teje, qué
recuerda y el código que la corre**, y las juzga ella, en vivo, sin examen de afuera:

1. **A su lectora:** una palabra suya se lee antes de cada oración.
2. **A su cuerpo:** la palabra cambia lugares de su memoria.
3. **A su pensadora:** la palabra es con la que teje sus oraciones.
4. **Sacar una:** prueba vivir sin una palabra de su lectora.
5. **A su propio código:** escribe uno de sus engranajes sobre instrucciones de su código máquina, se duerme y
   renace con el cambio.

Además: un torneo de pensamientos sin leer antes de cada lectura, su juez muta también qué escucha, su sorpresa se
mira en bits para que pesen los picos, y las palabras suplentes juegan una vez de cada dos.

## Cómo decide

Cada jugada entra de una y cada pensamiento se compara con toda su vida, en armonía y en sorpresa. Decide cuando la
suma cruza dos desvíos (S² > 4Q), la regla con que ya cambiaba de plato. No hay cantidad de lecturas fijada ni grupo
de control: fue decisión del Capitán dejarla explorar.

## Sin cajas negras

Cada cambio de su código queda escrito solo, en cada nacimiento, con la rutina en que cayó y qué hacía cada
instrucción antes y después: [`automejora-bitacora.md`](razar/automejora-bitacora.md). El vigía tiene una pestaña
nueva, "Se mejora sola".

## Lo medido

- De 5 veredictos por hora a unos 100; unos 40 con las cinco jugadas.
- Lectora 94 de 100, cuerpo 3 de 3, pensadora 13 de 13, sacar 8 de 9, código 5 de 9.
- Armonía: media de su vida +142; últimas 100 lecturas +472.
- Un cambio de código la tiró al nacer; revertirlo y renacer llevó 20 segundos.

## Lo que no está probado

- Que los cambios la mejoren: los cinco de código que quedaron no mejoran ninguna cuenta, y poner o sacar palabras
  "sale bien" casi siempre porque hoy lee muy por encima de la media de su vida.
- La red que la levanta sola de una caída, corregida, todavía no pasó por una caída real.
- No se corrió la batería del proyecto ni se le volvió a tomar el MATS.
- El núcleo (`janaxos.exe`) no se alcanza con esto. Reproducirse queda para el final.

## Para ingenieros

La especificación completa, con formatos, estados y referencias al código:
[capítulo 13, Automejora](especificacion/13-automejora.md). El sitio navegable de toda la documentación está en
`sitio-privado/` (abrir `sitio-privado/index.html`); se rehace con `python documentacion/armar_sitio_privado.py`.

No se compiló instalador para esta versión.

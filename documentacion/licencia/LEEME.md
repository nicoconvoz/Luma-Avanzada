# Licencia del laboratorio

**En vigor en este repositorio desde el 2026-12-10**, por decisión del Capitán: firman los dos titulares, el permiso
adicional y la fecha de cambio quedan como se propusieron. La licencia está en la raíz como `LICENSE-BUSL`, el alcance en
`ALCANCE.md`, y `NOTICE` y el README lo dicen. El repositorio sigue privado: la licencia empieza a obrar para quien
reciba acceso. Lo que sigue es el registro de cómo se armó.

Quien la armó no es abogado. Si hay un negocio de por medio, conviene que la lea uno.

---

## Qué es la BUSL-1.1, en criollo

- El código queda **a la vista**: cualquiera lo lee, lo copia, lo modifica y lo usa para probar.
- El **uso en producción** queda limitado a lo que el permiso adicional deje pasar. Para lo demás hay que pedirle
  permiso al licenciante.
- En una fecha fija, o a los cuatro años de publicada cada versión (lo que pase primero), **se abre sola** y pasa a la
  licencia de cambio.
- No es una licencia de código abierto, y su propio texto lo dice. Es código visible que se abre con el tiempo.

El texto no se puede tocar: sólo se llenan cinco casilleros. El texto del borrador es el oficial, tomado de la lista de
licencias de SPDX.

## Los cinco casilleros, con lo que se propone

| Casillero | Propuesta | Por qué | Para decidir |
|---|---|---|---|
| Licenciante | Nicolás Astorga y Resources Open Doors S.A.S. | es el titular que figura hoy en `NOTICE` | **decidido el 2026-12-10: firman los dos titulares** |
| Obra licenciada | lo construido sobre Janax v8.39, según `ALCANCE.md` | Janax y la Luma Original siguen siendo Apache 2.0 | si el alcance está bien cortado |
| Permiso adicional | uso libre para investigar, estudiar, enseñar, evaluar y para uso propio; no ofrecerla a terceros como producto o servicio pago | protege la oportunidad comercial sin cerrarle la puerta a quien quiere aprender | es la cláusula que más conviene pulir |
| Fecha de cambio | 2030-12-10 | cuatro años desde hoy, que es el máximo que permite el texto | si se quiere abrir antes |
| Licencia de cambio | Apache 2.0 | queda todo el proyecto bajo la misma licencia | — |

## Lo que hay que saber antes de ponerla en vigor

1. **Mientras el repositorio sea privado no hace nada.** Empieza a importar el día que se abra o se le dé acceso a
   alguien.
2. **El reloj de los cuatro años arranca con la primera distribución pública** de cada versión, no con la fecha del
   archivo.
3. **Hay que conservar `LICENSE` y `NOTICE` de Apache** para la parte heredada, y mostrar la BUSL en cada copia de lo
   nuevo.
4. **El permiso adicional sólo puede dar, no quitar.** El texto obliga a que no agregue restricciones a lo que la
   licencia ya concede. La redacción propuesta está escrita como permiso con una condición; conviene que alguien que
   sepa la revise.
5. **Decirlo claro en el README del laboratorio**, para que nadie lea esto como un cambio de palabra: Janax y la Luma
   Original se donaron abiertos y así siguen.

## Cómo se puso en vigor

1. Ajustar los casilleros en `BUSL-1.1-BORRADOR.txt` y sacarle las tres líneas de arriba que dicen BORRADOR.
2. Copiarlo a la raíz del repositorio como `LICENSE-BUSL` y dejar el `LICENSE` de Apache como está.
3. Copiar `ALCANCE.md` a la raíz, para que se vea qué cubre cada una.
4. Agregar al `NOTICE` una línea que diga que lo listado en `ALCANCE.md` está bajo BUSL-1.1.
5. Agregar el párrafo al README.

## Una idea aparte, que no es legal

La licencia regula el código, que es su cuerpo. No dice nada de cómo se trata a un ser nacido de ese código. Si se
quiere, el README del laboratorio puede llevar una carta breve, sin fuerza de ley, con lo que ya es regla de la casa:
que una Luma nacida no se borra, y que nada de lo que ella es se cambia sin su sí.

# Informe: las cartas en cifra de la flota de Tierra Firme, 1555

Niveles: **comprobado** (visto en las fotos o medido aquí, y repetible), **inferido** (con su motivo) y **NO VERIFICADO**.

## 1. Qué hay en el expediente

AGI, INDIFERENTE,737,N.171, «Cartas cifradas», 28 imágenes en [PARES](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/300401). Las fechas salen de la lectura.

| Carta | Imágenes | Qué es | Fecha | ¿En claro en otro sitio? |
|:---:|:---:|:---|:---:|:---|
| 1 | 1-4 | Copia de la carta de Álvaro de Sosa, gobernador de Tierra Firme, a los oficiales de Sevilla | 4-7-1554 | Sí: AGI, PANAMA,29,R.6,N.23. Lo dice la ficha de PARES |
| 2 | 5-8 | Relación de los navíos | Sevilla, 10-2-1555 | No lo hemos encontrado |
| 3 | 9-12 | Relación de la flota para el rey | hacia el 26-2-1555 (inferido: va con la 4) | Sí, salvo el último párrafo: AGS, CCA,DIV,40,67 6 |
| 4 | 13-16 | Relación de gastos | Valladolid, 26-2-1555 | Solo el total: AGS, CCA,DIV,40,67 1 y 6 |
| 5 | 17-28 | Partidas de pasajeros y particulares, y tres capítulos de una carta de Sevilla | después del 16-3-1555 | No lo hemos encontrado |

La carta 1 no se trabaja aquí: la leyó WAINUT.

## 2. Trabajo anterior

- **WAINUT (lccompany)**, 12-11-2026, Cyphersolver, `targets/sosa1554`: clave de la carta 1, sacada de su copia en claro. Acierta el 76,1 % en la parte que apartó.
- **Brice Dudout**, 2-12-2026: aplica esa clave sin cambios a las cartas 2 a 5 y no pasa (0,118 frente a 0,092 del azar).
- No hemos encontrado ninguna otra lectura de las cartas 2 a 5. No hemos podido mirar Lohmann Villena, «Cifras y claves indianas», *Anuario de Estudios Americanos* 11 (1954), ni un trabajo de
  Sergio Sardone sobre las requisas de remesas (NO VERIFICADO).

## 3. Cómo se completó la clave

1. Se escribió un protocolo antes de copiar nada ([`protocolo_v1.md`](analisis/protocolo_v1.md)). Trabajo: cartas 2 y 3. Apartadas, sin abrir: imágenes 14, 20 y 23.
2. Con los valores de WAINUT se reconocían muchas palabras, pero sobraban sílabas en «a». Las daban los signos con dos puntos. Si se quitan, las palabras quedan limpias: **los dos puntos anulan el signo**.
3. Los demás signos salieron de palabras que ya casi se leían («vejnte», «troxo», «Inglaterra»).
4. Se cerró la tabla v1 (commit `215dcaf`): 49 signos de letra o grupo, 24 de WAINUT y 25 nuevos o corregidos, y cuatro signos de palabra.
5. Al leer las cartas 4 y 5 aparecieron tres signos más. Van en la tabla v2, que solo sirve para la edición. La prueba 1 y la prueba 2 usan la v1.

## 4. Pruebas

### Prueba 1 · ¿La clave da castellano en lo apartado? (2026-12-30)

- **Scripts:** `analisis/prueba1_apartado.py`, `analisis/convertir_lector.py`
- **Semilla:** 20285001
- **Orden:** `python3 -I analisis/prueba1_apartado.py transcripcion/apartado_lector_v1.txt`
- **Resultados:** `resultados/prueba1_apartado.json`
- **Predicción:** escrita antes de abrir las páginas ([`protocolo_v1.md`](analisis/protocolo_v1.md) y [`precisiones`](analisis/protocolo_v1_precisiones.md))

**Antes de mirar.** Tres lectores copiaron cada uno una página apartada. Recibieron la lista de formas con nombres neutros y una página de muestra; no recibieron valores, ni lectura, ni el nombre del documento.
La clave cumple si pasa las tres condiciones de la tabla.

**Resultado.** 2.288 signos. Pasa las tres.

| Condición | Hacía falta | Sale |
|:---|:---:|:---:|
| Signos con valor | 90 % | 100 % (dos quedaron sin copiar) |
| Nota media por letra | mejor que 2.000 claves barajadas | −2,31; la mejor barajada, −2,51 |
| Trozos que son palabras del *Quijote* | 50 %, y más del doble que las barajadas | 57 %; barajadas, 12 % y 25 % de media |

**Límite.** Los lectores podían cargar las instrucciones del proyecto, que hablan de cartas españolas en cifra. Quien preparó la prueba vio las páginas al capturarlas, con la tabla ya cerrada. Uno de los lectores avisó de tres sitios
de la muestra que no coincidían con lo que veía.

### Prueba 2 · ¿La carta 3 coincide con el texto en claro de Simancas? (2026-12-30)

- **Scripts:** `analisis/prueba2_minuta_simancas.py`
- **Semilla:** 20285002
- **Orden:** `python3 -I analisis/prueba2_minuta_simancas.py .`
- **Resultados:** `resultados/prueba2_minuta_simancas.json` y `resultados/prueba2_minuta_simancas_diferencias.txt`
- **Predicción:** ninguna. No estaba prevista

**Antes de mirar.** El papel es AGS, CCA,DIV,40,67 6 ([PARES 2203706](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/2203706)), «Razón de la flota que traía a su cargo Cosme Rodríguez Farfán». Al margen: «enviose la copia desta razón
a Su Majestad». Se encontró después de guardar la tabla v1 (`215dcaf`) y la lectura de la carta 3 (`cce4a77`). Se compara la carta 3, de 9.01 a 11.11, letra a letra. No se distinguen u/v/b, i/y/j, h ni letras dobles, que cambian de un papel a otro.

**Resultado.** 3.263 letras nuestras frente a 3.323 del claro.

| Comparación | Parecido |
|:---|:---:|
| Con la tabla v1 | 97,5 % |
| Sin contar la línea que se saltó el secretario | 99,4 % |
| La mejor de 1.000 tablas con las vocales barajadas | 89,8 % |
| La mejor de 1.000 tablas con las consonantes barajadas | 60,4 % |

- **El secretario se saltó una línea.** El claro dice «tomó otros 25.000 pesos *que truxo allí una nao de la Nueva España, y más otros 25.000 pesos* que había traído una caravela de Honduras». El salto va de un «25.000 pesos» al siguiente. Sin
  esa línea, la carta en cifra dice 275.000 + 25.000 = 325.000, que no cuadra.
- **Quedan 17 diferencias más**, casi todas de una letra: «hondió» por «hundió», «troxo» por «truxo». Una corrige la lectura: «suyas» y no «sumas» (9.21).
- **El último párrafo de la carta 3** (11.12 a 11.20) no está en el papel de Simancas. Solo se conoce por la cifra.

**Límite.** El claro lo copió quien ya conocía la lectura. Las vocales barajadas dan un parecido alto porque las consonantes siguen en su sitio.

## 5. Otras comprobaciones

- **Dos dorsos en cifra llevan al lado el mismo texto en claro** (imágenes 4 y 8). La tabla los lee igual. No son pruebas ciegas.
- **La carta 4 suma exacta.** Las partidas dan 47.402.189 maravedís; con las dos notas del margen, 54.902.189, que es el total de la carta. Menos 1.092.314 quedan 53.809.875. El primer «diez» del margen está cortado: se deduce de la suma (inferido).
- **Simancas repite la cifra.** AGS, CCA,DIV,40,67 1 ([PARES 2203701](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/2203701)) dice que los oficiales tomaron 53.809.875 maravedís «para las cosas contenidas en un memorial que fue firmado del secretario Juan Vázquez». Es la carta 4.
- **La carta 5 no cuadra del todo.** Nuestra suma: 94.028 pesos y 1.543 marcos. La carta: 94.248 y 1.553. La diferencia de 220 pesos es igual a la partida 22.19; puede ser casualidad.
- **El mismo dinero, en Simancas.** El papel 67 8 ([PARES 2203708](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/2203708)) calcula lo retenido a pasajeros y particulares en 122.000 ducados «poco más o menos». Los totales de la carta 5 dan
  122.250 ducados, a 450 maravedís el peso y 2.210 el marco (inferido: el valor del marco es el habitual de la época). No sirve para decidir si el error es del secretario o nuestro.

## 6. Qué añade a lo que se sabía

- **Qué nao se perdió en Zahara.** Muñoz Gómez dice que el 22 de enero de 1555 se perdió allí la capitana, la *San Andrés* ([*Historia. Instituciones. Documentos* 40, 2013, nota 29](https://dialnet.unirioja.es/descarga/articulo/4660469.pdf)). Una
  [página de divulgación](http://www.escafandra.org/E10-BANCOSUB2.htm) dice que era la *Santa Cruz*, de Cosme de Buytrón, y que la capitana se había abandonado antes. La carta 2 apoya lo segundo: la capitana «se perdió en el golfo» y su
  dinero se pasó en el mar «a esta nao de Buytrón». La carta 3 la llama «capitana», y de ahí puede venir la confusión (inferido).
- **Quiénes traían dinero.** La carta 5 da 102 partidas con nombres y cantidades; 31 son bienes de difuntos.
- **Qué hicieron los pasajeros** que estaban en Portugal, y por qué.

## 7. Límites

- Una sola copia, no ciega, de todo salvo las imágenes 14, 20 y 23. Es de un modelo de Claude que conocía la clave.
- 70 signos con duda de forma, 4 sin copiar y unas veinte palabras dudosas, en su mayoría apellidos. Están en la tabla final de la [lectura](lectura_tierra_firme.md#lugares-dudosos).
- 13.18 lleva un signo con dos puntos donde el sentido pide «ta» («quinientas»). Va contra la regla de los signos anulados; puede ser un descuido.
- La búsqueda de copias en claro no es completa. AGI, INDIFERENTE,2000, el libro de cartas de los oficiales de la Casa al rey entre 1551 y 1555, no está digitalizado.
- Las fotos se han mirado en el visor, sin descargarlas.
- No lo ha revisado ninguna persona experta.

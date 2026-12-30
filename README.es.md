# Cartas en cifra de la flota de Tierra Firme, 1555: un estudio reproducible

[English](README.md) · **Español**

**Parte de la serie [Cartas en clave](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md).**

> **Estado:**
> - **Las cuatro cartas se leen enteras**, con unas veinte palabras dudosas, casi todas apellidos. [Aquí está la lectura](lectura_tierra_firme.md).
> - **La clave no es toda nuestra.** La empezó WAINUT con la carta 1. Aquí se corrige una regla y se añaden los signos que faltaban.
> - **Está comprobada con un texto de la época.** Después de leerlas encontramos en Simancas, en claro, casi toda la carta 3: coincide en el
>   97,5 % de las letras, y en el 99,4 % sin contar una línea que se saltó el secretario.
> - De las cartas 2, 4 y 5 no hemos encontrado ninguna lectura anterior ([límites](#límites)).
> - Aviso en Cyphersolver: [5486](https://github.com/dbourdeau/cyphersolver/issues/5486). **Falta** que lo revise una persona experta.

**Ir a:** [Contexto y personajes](#contexto-histórico-y-personajes) · [Qué dicen](#qué-dicen-en-español-y-en-inglés) · [La clave y el sistema](#la-clave-y-el-sistema-de-cifrado) · [Pruebas](#todas-las-pruebas-en-orden) · [Límites](#límites) · [Reproducirlo](#cómo-reproducirlo)

## Resumen ejecutivo

*Última actualización: 30 de diciembre de 2026.*

En enero de 1555 empezó a llegar a España la flota de **Cosme Rodríguez Farfán**, con el oro y la plata de Panamá y Perú. Fue un desastre: dos naos se
perdieron en alta mar, otra encalló cerca de Zahara con más de 150 ahogados, tres no aparecían y cinco acabaron en Portugal. De los 325.000 pesos del
rey, solo 150.000 estaban a salvo.

Estas cartas cuentan al rey, en cifra, tres cosas: qué se ha salvado, en qué se va a gastar y **cuánto traían los pasajeros**, con nombres y cantidades.
Esto último era delicado: la Corona estaba reteniendo ese dinero.

Están en el Archivo General de Indias (INDIFERENTE,737,N.171) y se ven en [PARES](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/300401).
Son cinco cartas. La primera, del gobernador de Tierra Firme, ya tenía copia en claro. Aquí se leen las otras cuatro: unos 13.700 signos.

Este es un estudio histórico y lingüístico. «Cifra», «clave» y «descifrar» se refieren solo a estos textos del siglo XVI.

### Lo que sabemos

- **La clave funciona donde no se usó para hacerla** (comprobado). Se cerró con las cartas 2 y 3 y se probó en tres páginas de las cartas 4 y 5, copiadas por
  lectores que no conocían la clave (prueba 1).
- **La carta 3 coincide con su borrador en claro** (comprobado), guardado en Simancas (prueba 2).
- **Las cuentas cuadran** (comprobado). Las partidas de la carta 4 suman exactamente lo que dice la carta, y otro papel de Simancas repite la misma cifra:
  53.809.875 maravedís.
- **Un signo con dos puntos no vale nada.** Es lo que impedía leer estas cartas con la clave ya publicada.
- **La carta 2 aclara qué nao se perdió en Zahara**: la de Cosme Buytrón. La capitana se hundió antes, en alta mar, y su dinero se había pasado a esta.

### Lo que no sabemos

- **Por qué la carta 5 no suma lo que dice.** Nos faltan 220 pesos de 94.248 y 10 marcos de 1.553.
- **Cómo se escriben unos diez apellidos.**
- **Si queda en claro la carta de los oficiales de Sevilla del 16 de marzo de 1555.** Podría estar en un libro de Indias que
  [no está digitalizado](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/437415).

## Contexto histórico y personajes

**Por qué se escribieron.** El rey debía mucho dinero a los banqueros alemanes y flamencos, y lo pagaba con la plata que venía de América. Aquella flota
ya estaba gastada antes de llegar: 100.000 ducados para los Fúcares, 400.000 para los Schetz y 154.085 más para Juan Jacobo Fúcar.

**Qué se jugaba.** Con la mitad del dinero perdida o sin llegar, el Consejo de Hacienda decidió gastar primero en lo urgente: devolver depósitos,
enviar al virrey al Perú, pagar armadas y las fronteras de África. A los banqueros les quedó el resto.

**Qué pasaba con los pasajeros.** El rey mandó retener el oro de los particulares. Los que estaban en Portugal se enteraron y se quedaron allí. El
Consejo de Indias se opuso a la medida en una [consulta del 6 de febrero de 1555](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/300353).

**Quién es quién**

- *Escriben:* los oficiales de la **[Casa de la Contratación](https://es.wikipedia.org/wiki/Casa_de_Contrataci%C3%B3n_de_Indias)** de Sevilla, que
  controlaba el comercio con América; y, desde Valladolid, **[Juan Vázquez de Molina](https://es.wikipedia.org/wiki/Juan_V%C3%A1zquez_de_Molina)**,
  secretario del rey.
- *Reciben:* «V. M.»; creemos que **[Carlos V](https://es.wikipedia.org/wiki/Carlos_I_de_Espa%C3%B1a)**, que estaba en Bruselas (inferido).
- *Se menciona a:* **Cosme Rodríguez Farfán**, capitán de la flota; **Francisco Tello**, tesorero de la Casa, enviado a rescatar la plata; los
  **[Fúcares](https://es.wikipedia.org/wiki/Fugger)** (Fugger), banqueros de Augsburgo; y **Álvaro de Sosa**, gobernador de Tierra Firme, autor de la carta 1.

## Qué dicen, en español y en inglés

Todo lo de estas tablas está en cifra. Aquí van los pasajes principales, con la ortografía regularizada. Texto completo, con la ortografía de las cartas:
[español](lectura_tierra_firme.md) · [inglés](lectura_tierra_firme.en.md).

**Carta 2. Sevilla, 10 de febrero de 1555: los navíos**

| Español | Inglés |
|:---|:---|
| «De manera que lo que hasta ahora se sabe que está en salvo son ciento y cincuenta mil pesos.» | «So what is known to be safe up to now is one hundred and fifty thousand pesos.» |
| «En la nao de Cosme Buytrón, que se perdió en la costa de Tarifa, venían veinte y cinco mil pesos que el mismo Cosme Buytrón recibió en Tierra Firme.» | «In the ship of Cosme Buytrón, lost on the coast of Tarifa, came twenty-five thousand pesos that Cosme Buytrón himself received in Tierra Firme.» |
| «En la dicha [nao] venían otros veinte y cinco mil pesos que traía de Tierra Firme la nao capitana que se perdió en el golfo, y en la mar los pasaron a esta nao de Buytrón.» | «In the said [ship] came another twenty-five thousand pesos that the flagship lost in mid-ocean was bringing from Tierra Firme; they were moved at sea to this ship of Buytrón's.» |

**Carta 3. Relación para el rey**

| Español | Inglés |
|:---|:---|
| «En la nao que dio al través cerca de Tarifa se ahogaron más de ciento y cincuenta personas.» | «In the ship that ran ashore near Tarifa more than one hundred and fifty persons were drowned.» |
| «Algo de ello se había sacado por los de la tierra y lo habían repartido, y lo demás quedaba en el buque de la nao y caído en el arena.» | «Some of it had been taken out by the people of the district, who had shared it out, and the rest was in the hull of the ship and fallen in the sand.» |
| «Habrá harto trabajo en proveerse los ciento y cincuenta mil ducados del cambio que mandó que se le enviasen […] y ahora no habrá quien los dé.» | «It will be very hard to provide the one hundred and fifty thousand ducats of the exchange that Your Majesty ordered to be sent […] and now there will be no one to lend them.» |

**Carta 4. Valladolid, 26 de febrero de 1555: en qué se gasta**

| Español | Inglés |
|:---|:---|
| «Para el visorrey del Perú, para el despacho de su viaje, seis cuentos.» | «For the viceroy of Peru, for the dispatch of his voyage, six million [maravedís].» |
| «Para la armada de Santo Domingo, que han de ser tres naos y dos pataches […], veinte y siete mil ducados.» | «For the fleet for Santo Domingo, which is to be three ships and two tenders […], twenty-seven thousand ducats.» |
| «Quedan que serán menester para todas las cosas susodichas cincuenta y tres cuentos ochocientos y nueve mil ochocientos y setenta y cinco maravedís.» | «There remain, as needed for all the above, fifty-three million eight hundred and nine thousand eight hundred and seventy-five maravedís.» |

**Carta 5. Lo de los pasajeros y particulares**

| Español | Inglés |
|:---|:---|
| «Todos los pasajeros que en Portugal se hallaron […] se quedaron allí con su oro y plata, porque supieron que metiéndolo en esta casa no se les había de dar.» | «All the passengers who found themselves in Portugal […] stayed there with their gold and silver, because they learned that if they brought it into this House it would not be given to them.» |
| «Hemos dicho al fiscal que procure de saber dónde están y haga la diligencia que convenga para traer el oro que traen a la casa.» | «We have told the prosecutor to find out where they are and to take whatever steps are needed to bring the gold they carry to the House.» |

La carta 5 da además 102 partidas con nombres. Son casi un censo de quién mandaba dinero desde América:

| Nao | Partidas | Pesos | Marcos de plata |
|:---|:---:|:---:|:---:|
| Juan Bautista Preve | 5 | 4.103 | – |
| Antonio Corço | 2 | – | 212 |
| Sebastián de Flores | 7 | 11.601 | 340 |
| Diego de Lepe | 44 | 40.463 | 110 |
| Marcos de Nápoles | 2 | – | 620 |
| Alonso Pérez Granillo | 21 | 14.896 | 261 |
| Martín García | 21 | 22.965 | – |
| **Total** | **102** | **94.028** | **1.543** |

De ellas, 31 son bienes de difuntos: gente que murió en América y cuyo dinero volvía a sus herederos. Suman 24.185 pesos.

<!-- clave -->
## La clave y el sistema de cifrado

**De quién es.** WAINUT (lccompany) sacó la clave de la carta 1 y la publicó el 12 de noviembre de 2026 en
[Cyphersolver](https://github.com/dbourdeau/cyphersolver/tree/main/targets/sosa1554). Brice Dudout la probó sin cambios en las otras cartas y no funcionó.
Aquí se ha visto por qué, y se ha completado.

**Cómo es.** Cada signo vale una letra o un grupo de dos consonantes. Las palabras van separadas. Un punto añade la vocal:

![El signo c vale d; con un punto encima, da; con un punto debajo, de; con dos puntos, no se lee](docs/img/marcas.svg)

*Dibujo propio: la forma es esquemática.*

**Lo que se corrige.** La clave publicada leía los dos puntos encima como «+a». En realidad **anulan el signo**: están para despistar. Hay 139.

**Las letras**

<!-- tabla -->

| Vale | Ya en la clave de WAINUT | Hallado aquí |
|:---:|:---:|:---:|
| **a** | g | n con s larga |
| **b** | a | u con s larga |
| **c** | r · x |  |
| **ç** |  | k invertida |
| **ch** |  | a con g abierta |
| **cl** |  | a con Λ |
| **cr** |  | a con u |
| **d** | c |  |
| **dr** |  | r con u |
| **e** | s baja |  |
| **f** | 4 | s alta y tendida |
| **fr** |  | p cruzada |
| **g** | n |  |
| **gl** |  | Λ sola (1) |
| **gr** |  | c con rabo (1) |
| **h** |  | g de lazo cerrado |
| **i** | punto suelto |  |
| **j** |  | e |
| **l** | Λ · c vuelta |  |
| **ll** |  | v doble o cerrada |
| **m** |  | o con r y lazo final |
| **n** | m · o con r, abiertas |  |
| **ñ** |  | d con e |
| **o** | a con ʒ | σ · b |
| **p** | i |  |
| **pl** |  | Λ cruzada |
| **pr** |  | x cruzada en la base |
| **qu** | d redonda |  |
| **r** | u · Λ con g |  |
| **rr** |  | ω ancha |
| **s** | q · y larga | x con u y un arco encima |
| **t** | ω |  |
| **tr** |  | ρ con rabo |
| **u** | o | ε con g |
| **v** | 3 |  |
| **x** |  | o con rabo · ε con rabo |
| **y** | 7 | trazo alto con v |
| **z** |  | θ |

<!-- /tabla -->

*(1): sale una sola vez. Las formas se describen por la letra a la que se parecen; no hay dibujo exacto.*

**Palabras enteras**, todas halladas aquí

| Signo | Vale |
|:---:|:---:|
| g grande con o | para |
| b y o con una raya encima | V. M. (vuestra majestad) |
| f cruzada con i | ducado; con q detrás, ducados |
| c y a | dicho; con q detrás, dichos |

**Una excepción.** La c con dos puntos delante de «r» no está anulada: vale «da» («dar»). Sale tres veces.

**Cuánta seguridad hay.** De los 13.763 signos copiados, 10.600 (77 %) se leen con valores de WAINUT; 3.020 (22 %), con valores hallados aquí; 139 (1 %)
están anulados; y 4 no se han podido copiar. En 70 hay duda de forma. Está [contado aquí](resultados/recuento_v1.json).
<!-- /clave -->

## Cambios recientes y conclusiones

### Las cartas 2 a 5 se leen con la clave de la carta 1, corregida · 30 de diciembre de 2026

- Los dos puntos anulan el signo. Con eso y 28 signos más, la clave de WAINUT lee las otras cuatro cartas.
- Funcionó en tres páginas que se habían reservado y que copiaron lectores sin conocer la clave.
- Después encontramos en Simancas el borrador en claro de la carta 3. Coincide, y descubre que el secretario se saltó una línea al cifrar.

## Todas las pruebas, en orden

| Prueba | Pregunta | Resultado | Medida |
|:---:|:---|:---:|:---:|
| 1 | ¿Da castellano la clave en las tres páginas reservadas? | Sí | −2,31; la mejor de 2.000 claves barajadas, −2,51 |
| 2 | ¿Coincide la carta 3 con el borrador en claro de Simancas? | Sí | parecido del 97,5 %; la mejor barajada, 90 % |

La medida de la prueba 1 es la nota media por letra en un modelo del *Quijote*: cuanto más cerca de cero, más castellano. En la prueba 2, 100 % es el mismo
texto letra por letra; sin contar la línea que se saltó el secretario, sube al 99,4 %. Detalle y límites en [`informe_tierra_firme.md`](informe_tierra_firme.md).

## Límites

- **El borrador de Simancas es de la época.** Quien lo leyera ya conocía el contenido de la carta 3, menos su último párrafo. No es una noticia nueva; lo
  nuevo es leer la carta en cifra.
- **Puede haber copias en claro de las otras.** Hemos buscado en PARES sin agotar la búsqueda.
- **Falta bibliografía por mirar**, sobre todo Lohmann Villena, «Cifras y claves indianas» (1954). NO VERIFICADO.
- **Casi todo lo copió un solo lector**, un modelo de Claude, que ya conocía la clave. Solo las tres páginas de la prueba 1 se copiaron a ciegas.
- **La prueba 2 no es ciega ni estaba prevista.** La tabla y la copia, eso sí, estaban guardadas antes de encontrar el borrador.
- **Las fotos no están aquí.** Se han mirado en el visor de PARES, sin descargarlas.

## Cómo reproducirlo

Los programas solo leen las copias de estas cartas. La prueba 1 necesita además el texto del *Quijote* (Proyecto Gutenberg, libro 2000, en
`datos/referencia/pg2000_es_quijote.txt`). Ver [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md).

```bash
python3 -I analisis/leer.py transcripcion/carta3_v1.txt tabla_v2
python3 -I analisis/prueba1_apartado.py transcripcion/apartado_lector_v1.txt
python3 -I analisis/prueba2_minuta_simancas.py .
python3 -I analisis/sumas.py .
python3 -I analisis/recuento.py .
```

## Licencia y créditos

- **Documentos e imágenes:** Ministerio de Cultura, Archivo General de Indias (INDIFERENTE,737,N.171) y Archivo General de Simancas (CCA,DIV,40,67), PARES.
  Documentos en dominio público.
- **La clave de partida** es de WAINUT (lccompany), en [Cyphersolver](https://github.com/dbourdeau/cyphersolver), proyecto de Dan Bourdeau (entrada 2192). La
  primera prueba en las cartas 2 a 5 es de Brice Dudout.
- **Este trabajo:** código con licencia MIT ([LICENSE](LICENSE)); textos, figuras y resultados, con CC BY 4.0 ([LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md)).
- Copia, clave y lectura hechas con Claude Code (Claude, de Anthropic), dirigido por el autor.

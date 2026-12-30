# Cipher letters on the Tierra Firme fleet, 1555: a reproducible study

**English** · [Español](README.es.md)

**Part of the series [Letters in cipher](https://github.com/coforfe/cartas-cifradas).**

> **Status:**
> - **All four letters are read in full**, with some twenty doubtful words, nearly all surnames. [Here is the reading](lectura_tierra_firme.en.md).
> - **The key is not all ours.** WAINUT began it from letter 1. Here one rule is corrected and the missing signs are added.
> - **It has been checked against a text of the time.** After reading the letters we found almost all of letter 3 in clear in Simancas: 97.5 %
>   of the letters agree, and 99.4 % leaving out a line that the scribe skipped.
> - We have found no earlier reading of letters 2, 4 and 5 ([limits](#limits)).
> - Notice in Cyphersolver: [5486](https://github.com/dbourdeau/cyphersolver/issues/5486). **Still needed:** review by an expert.

**Go to:** [Context and people](#historical-context-and-people) · [What they say](#what-they-say-in-spanish-and-in-english) · [The key and the system](#the-key-and-the-cipher-system) · [Tests](#all-the-tests-in-order) · [Limits](#limits) · [Reproduce it](#how-to-reproduce-it)

## Executive summary

*Last updated: 30 December 2026.*

In January 1555 the fleet of **Cosme Rodríguez Farfán** began to reach Spain with the gold and silver of Panama and Peru. It was a disaster: two ships
were lost in mid-ocean, another ran ashore near Zahara with more than 150 drowned, three were missing and five ended up in Portugal. Of the king's 325,000
pesos, only 150,000 were safe.

These letters tell the king three things in cipher: what has been saved, what it will be spent on, and **how much the passengers were bringing**, with
names and amounts. The last was a delicate matter: the Crown was withholding that money.

They are in the Archivo General de Indias (INDIFERENTE,737,N.171) and can be seen on [PARES](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/300401).
There are five letters. The first, from the governor of Tierra Firme, already had a copy in clear. Here the other four are read: some 13,700 signs.

This is a historical and linguistic study. "Cipher", "key" and "decipher" refer only to these sixteenth-century texts.

### What we know

- **The key works where it was not used to make it** (checked). It was closed on letters 2 and 3 and tested on three pages of letters 4 and 5, copied by
  readers who did not know the key (test 1).
- **Letter 3 agrees with its draft in clear** (checked), kept in Simancas (test 2).
- **The accounts add up** (checked). The items of letter 4 add up to exactly what the letter says, and another Simancas paper repeats the same figure:
  53,809,875 maravedís.
- **A sign with two dots stands for nothing.** That is what stopped these letters being read with the key already published.
- **Letter 2 makes clear which ship was lost at Zahara**: Cosme Buytrón's. The flagship had sunk earlier, in mid-ocean, and her money had been moved to this one.

### What we do not know

- **Why letter 5 does not add up to what it says.** We are 220 pesos short of 94,248, and 10 marks short of 1,553.
- **How some ten surnames are spelled.**
- **Whether the Seville officials' letter of 16 March 1555 survives in clear.** It could be in a book of the Indies that
  [has not been digitised](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/437415).

## Historical context and people

**Why they were written.** The king owed a great deal of money to German and Flemish bankers, and paid it with the silver that came from America. That
fleet was already spent before it arrived: 100,000 ducats for the Fuggers, 400,000 for the Schetz and another 154,085 for Hans Jakob Fugger.

**What was at stake.** With half the money lost or missing, the Council of Finance decided to spend first on what was urgent: returning deposits, sending
the viceroy to Peru, paying fleets and the African frontiers. The bankers were left with the rest.

**What happened to the passengers.** The king ordered the gold of private persons to be withheld. Those who were in Portugal heard of it and stayed there. The
Council of the Indies opposed the measure in an [opinion of 6 February 1555](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/300353).

**Who is who**

- *Writing:* the officials of the **[Casa de la Contratación](https://es.wikipedia.org/wiki/Casa_de_Contrataci%C3%B3n_de_Indias)** in Seville, which
  controlled trade with America; and, from Valladolid, **[Juan Vázquez de Molina](https://es.wikipedia.org/wiki/Juan_V%C3%A1zquez_de_Molina)**, the king's
  secretary.
- *Receiving:* "Your Majesty"; we think **[Charles V](https://en.wikipedia.org/wiki/Charles_V,_Holy_Roman_Emperor)**, who was in Brussels (inferred).
- *Mentioned:* **Cosme Rodríguez Farfán**, captain of the fleet; **Francisco Tello**, treasurer of the House, sent to recover the silver; the
  **[Fuggers](https://en.wikipedia.org/wiki/Fugger_family)**, bankers of Augsburg; and **Álvaro de Sosa**, governor of Tierra Firme, author of letter 1.

## What they say, in Spanish and in English

Everything in these tables is in cipher. These are the main passages, with regularised spelling. Full text, with the spelling of the letters:
[Spanish](lectura_tierra_firme.md) · [English](lectura_tierra_firme.en.md).

**Letter 2. Seville, 10 February 1555: the ships**

| Spanish | English |
|:---|:---|
| «De manera que lo que hasta ahora se sabe que está en salvo son ciento y cincuenta mil pesos.» | "So what is known to be safe up to now is one hundred and fifty thousand pesos." |
| «En la nao de Cosme Buytrón, que se perdió en la costa de Tarifa, venían veinte y cinco mil pesos que el mismo Cosme Buytrón recibió en Tierra Firme.» | "In the ship of Cosme Buytrón, lost on the coast of Tarifa, came twenty-five thousand pesos that Cosme Buytrón himself received in Tierra Firme." |
| «En la dicha [nao] venían otros veinte y cinco mil pesos que traía de Tierra Firme la nao capitana que se perdió en el golfo, y en la mar los pasaron a esta nao de Buytrón.» | "In the said [ship] came another twenty-five thousand pesos that the flagship lost in mid-ocean was bringing from Tierra Firme; they were moved at sea to this ship of Buytrón's." |

**Letter 3. Account for the king**

| Spanish | English |
|:---|:---|
| «En la nao que dio al través cerca de Tarifa se ahogaron más de ciento y cincuenta personas.» | "In the ship that ran ashore near Tarifa more than one hundred and fifty persons were drowned." |
| «Algo de ello se había sacado por los de la tierra y lo habían repartido, y lo demás quedaba en el buque de la nao y caído en el arena.» | "Some of it had been taken out by the people of the district, who had shared it out, and the rest was in the hull of the ship and fallen in the sand." |
| «Habrá harto trabajo en proveerse los ciento y cincuenta mil ducados del cambio que mandó que se le enviasen […] y ahora no habrá quien los dé.» | "It will be very hard to provide the one hundred and fifty thousand ducats of the exchange that Your Majesty ordered to be sent […] and now there will be no one to lend them." |

**Letter 4. Valladolid, 26 February 1555: what it is spent on**

| Spanish | English |
|:---|:---|
| «Para el visorrey del Perú, para el despacho de su viaje, seis cuentos.» | "For the viceroy of Peru, for the dispatch of his voyage, six million [maravedís]." |
| «Para la armada de Santo Domingo, que han de ser tres naos y dos pataches […], veinte y siete mil ducados.» | "For the fleet for Santo Domingo, which is to be three ships and two tenders […], twenty-seven thousand ducats." |
| «Quedan que serán menester para todas las cosas susodichas cincuenta y tres cuentos ochocientos y nueve mil ochocientos y setenta y cinco maravedís.» | "There remain, as needed for all the above, fifty-three million eight hundred and nine thousand eight hundred and seventy-five maravedís." |

**Letter 5. What belonged to passengers and private persons**

| Spanish | English |
|:---|:---|
| «Todos los pasajeros que en Portugal se hallaron […] se quedaron allí con su oro y plata, porque supieron que metiéndolo en esta casa no se les había de dar.» | "All the passengers who found themselves in Portugal […] stayed there with their gold and silver, because they learned that if they brought it into this House it would not be given to them." |
| «Hemos dicho al fiscal que procure de saber dónde están y haga la diligencia que convenga para traer el oro que traen a la casa.» | "We have told the prosecutor to find out where they are and to take whatever steps are needed to bring the gold they carry to the House." |

Letter 5 also gives 102 entries with names. They are almost a census of who was sending money from America:

| Ship | Entries | Pesos | Marks of silver |
|:---|:---:|:---:|:---:|
| Juan Bautista Preve | 5 | 4,103 | – |
| Antonio Corço | 2 | – | 212 |
| Sebastián de Flores | 7 | 11,601 | 340 |
| Diego de Lepe | 44 | 40,463 | 110 |
| Marcos de Nápoles | 2 | – | 620 |
| Alonso Pérez Granillo | 21 | 14,896 | 261 |
| Martín García | 21 | 22,965 | – |
| **Total** | **102** | **94,028** | **1,543** |

Of these, 31 are estates of the dead: people who died in America and whose money was going back to their heirs. They add up to 24,185 pesos.

<!-- clave -->
## The key and the cipher system

**Whose it is.** WAINUT (lccompany) worked out the key of letter 1 and published it on 12 November 2026 in
[Cyphersolver](https://github.com/dbourdeau/cyphersolver/tree/main/targets/sosa1554). Brice Dudout tried it unchanged on the other letters and it did not work.
Here we found out why, and completed it.

**What it is like.** Each sign stands for a letter or a group of two consonants. Words are kept apart. One dot adds the vowel:

![The sign c is d; with a dot above, da; with a dot below, de; with two dots, it is not read](docs/img/marks.svg)

*Our own drawing: the shape is schematic.*

**What is corrected.** The published key read two dots above as "+a". In fact they **cancel the sign**: it is there to mislead. There are 139.

**The letters**

<!-- tabla -->

| Value | Already in WAINUT's key | Found here |
|:---:|:---:|:---:|
| **a** | g | n joined to long s |
| **b** | a | u joined to long s |
| **c** | r · x |  |
| **ç** |  | reversed k |
| **ch** |  | a joined to open g |
| **cl** |  | a joined to Λ |
| **cr** |  | a joined to u |
| **d** | c |  |
| **dr** |  | r joined to u |
| **e** | low s |  |
| **f** | 4 | tall slanting s |
| **fr** |  | crossed p |
| **g** | n |  |
| **gl** |  | Λ alone (1) |
| **gr** |  | c with a tail (1) |
| **h** |  | g with closed loop |
| **i** | single dot |  |
| **j** |  | e |
| **l** | Λ · reversed c |  |
| **ll** |  | double or closed v |
| **m** |  | o joined to r, final loop |
| **n** | m · o joined to r, open |  |
| **ñ** |  | d joined to e |
| **o** | a joined to ʒ | σ · b |
| **p** | i |  |
| **pl** |  | crossed Λ |
| **pr** |  | x crossed at the foot |
| **qu** | round d |  |
| **r** | u · Λ joined to g |  |
| **rr** |  | wide ω |
| **s** | q · long y | x with u and an arc above |
| **t** | ω |  |
| **tr** |  | ρ with a tail |
| **u** | o | ε joined to g |
| **v** | 3 |  |
| **x** |  | o with a tail · ε with a tail |
| **y** | 7 | tall stroke joined to v |
| **z** |  | θ |

<!-- /tabla -->

*(1): occurs only once. Shapes are described by the letter they resemble; there is no exact drawing.*

**Whole words**, all found here

| Sign | Value |
|:---:|:---:|
| large g with o | para |
| b and o with a stroke above | V. M. (vuestra majestad) |
| crossed f with i | ducado; followed by q, ducados |
| c and a | dicho; followed by q, dichos |

**One exception.** A c with two dots before "r" is not cancelled: it is "da" ("dar"). It occurs three times.

**How sure this is.** Of the 13,763 signs copied, 10,600 (77 %) are read with WAINUT's values; 3,020 (22 %) with values found here; 139 (1 %) are
cancelled; and 4 could not be copied. In 70 the shape is in doubt. It is [counted here](resultados/recuento_v1.json).
<!-- /clave -->

## Recent changes and conclusions

### Letters 2 to 5 are read with the key of letter 1, corrected · 30 December 2026

- Two dots cancel the sign. With that and 28 more signs, WAINUT's key reads the other four letters.
- It worked on three pages that had been set aside and that were copied by readers who did not know the key.
- We then found the draft of letter 3 in clear in Simancas. It agrees, and it shows that the scribe skipped a line when enciphering.

## All the tests, in order

| Test | Question | Result | Measure |
|:---:|:---|:---:|:---:|
| 1 | Does the key give Spanish on the three pages set aside? | Yes | −2.31; the best of 2,000 shuffled keys, −2.51 |
| 2 | Does letter 3 agree with the draft in clear in Simancas? | Yes | 97.5 % alike; the best shuffled key, 90 % |

The measure in test 1 is the mean score per letter in a model of *Don Quijote*: the closer to zero, the more Spanish. In test 2, 100 % is the same text
letter for letter; leaving out the line the scribe skipped, it rises to 99.4 %. Detail and limits in [`informe_tierra_firme.md`](informe_tierra_firme.md) (in Spanish).

## Limits

- **The Simancas draft is of the time.** Whoever read it already knew what letter 3 says, except its last paragraph. That is not news; what is new is
  reading the letter in cipher.
- **There may be copies in clear of the others.** We searched PARES, but not exhaustively.
- **Some literature is still to be looked at**, above all Lohmann Villena, "Cifras y claves indianas" (1954). NOT VERIFIED.
- **Almost everything was copied by a single reader**, a Claude model, which already knew the key. Only the three pages of test 1 were copied blind.
- **Test 2 is neither blind nor planned.** The table and the copy, though, had been saved before the draft was found.
- **The photographs are not here.** They were looked at in the PARES viewer, without downloading them.

## How to reproduce it

The programs only read the copies of these letters. Test 1 also needs the text of *Don Quijote* (Project Gutenberg, book 2000, at
`datos/referencia/pg2000_es_quijote.txt`). See [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md) (in Spanish).

```bash
python3 -I analisis/leer.py transcripcion/carta3_v1.txt tabla_v2
python3 -I analisis/prueba1_apartado.py transcripcion/apartado_lector_v1.txt
python3 -I analisis/prueba2_minuta_simancas.py .
python3 -I analisis/sumas.py .
python3 -I analisis/recuento.py .
```

## Licence and credits

- **Documents and images:** Ministerio de Cultura, Archivo General de Indias (INDIFERENTE,737,N.171) and Archivo General de Simancas (CCA,DIV,40,67), PARES.
  Documents in the public domain.
- **The starting key** is by WAINUT (lccompany), in [Cyphersolver](https://github.com/dbourdeau/cyphersolver), a project by Dan Bourdeau (entry 2192). The
  first test on letters 2 to 5 is by Brice Dudout.
- **This work:** code under the MIT licence ([LICENSE](LICENSE)); texts, figures and results under CC BY 4.0 ([LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md)).
- Copy, key and reading made with Claude Code (Claude, by Anthropic), directed by the author.

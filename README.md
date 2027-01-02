# The Marquis of la Hinojosa to Juan Vivas, Milan, March 1615

[Versión en español](README.es.md) · **Part of the series [Letters in cipher](https://github.com/coforfe/cartas-cifradas).**

Biblioteca Nacional de España, **Mss/1031, ff. 63r-65r** ([viewer, images 65 to 67](https://bnedigital.bne.es/bd/es/viewer?id=10e18ed7-235b-405b-beb0-5980702f7a70&page=65)). Original letter, almost all in cipher, with no decipherment beside it.

**In short.** Spain is at war with the Duke of Savoy. The Marquis of la Hinojosa, governor of Milan, has to enter Piedmont from Lombardy while the Marquis of Santa Cruz arrives by sea with the men from Naples. But Santa Cruz does not arrive. Hinojosa explains to the ambassador in Genoa that everything is ready on his side: hay and oats beside the Po and the Ticino, powder and match on the way to the coast, and troops waiting in the Langhe. What worries him is that Madrid may blame him for the delay.

**The key was already known.** It is the one Vivas used in 1610, rebuilt by Brice Dudout in [Cyphersolver](https://github.com/dbourdeau/cyphersolver/tree/main/targets/vivas1610). Here it reads a letter that had no decipherment, gains fifteen values, has one corrected, and turns out to have signs that stand for nothing. Of the 569 words in cipher, **525 (92.3%)** read whole.

## Translation

The Spanish text is in the [Spanish version](README.es.md#lectura). Square brackets mark what the binding hides; *italics* mark what is only a proposal. The line-by-line reading, in the spelling of the signs, is in [`resultados/lectura_v1.txt`](resultados/lectura_v1.txt).

> I have understood from your letter of the 2nd how you wrote to His Majesty by the courier of this […] that from the 15th onwards those munitions would be ready, and that you would ask me to let the lords *Counts* of Lemos and Marquis of Santa Cruz know the time when I could enter Piedmont, so that they might fit the marquis's departure from there to it.
>
> What I agreed with him before he left where you are, as you will have seen in my letters, was that on reaching Naples, and once what has to come from that kingdom was ready, he would send me word; because, that being the part which still had no shape, it was necessary to wait for it to take one, and to follow the one it gave us. As for having ready what he is to take from here, there could be no failing in it of any kind, in the way already *offered*; and to avoid the *difficulty* of fodder, should the marquis come so early that there was none in the fields, I laid in hay and oats on the banks of the Po and the Ticino, *in full view*, to carry them along the rivers wherever they were needed, and so I wrote to the marquis *then*, and to you. But out of regard for the marquis I told him on the *first* of this month that there would be no failing on my part. I *answer the same* now, and that if the marquis arrived today […] I would enter Piedmont today, and could always […] entered it, were it not for lack of what we expect from Naples, to be brought from Leghorn.
>
> So it is that, and […], that will cause delay if there is any; and in Spain, as you wrote the other day, they will think it […], which has given me much concern, and *more when I consider* that I have several times made known to you the rea[di]ness and preparation with which I stand to see to this, which I would have thought you had *represented* to […], instead of what you tell me now, that in Madrid they may infer the neglect on my part which I note above; which [does not even] enter my thoughts. Rather I assure you that, considering the *accidents* which by land and by [sea] may *delay* the marquis's coming, I am resolved, if it drags on and the weather clears a little, so that it can be borne, not to wait for him to enter […]. For this, should it happen, would not only be no *difficulty* [to the] enterprise but, in my judgement, of great service; since without […], seeing no stir over there, it would draw after [it] the best of the duke's forces.
>
> The match and pow[der] will travel to the coast as soon as the [moun]tain can be crossed, which they say is closed; and because of the same difficulty the part of Tommaso Caracciolo's tercio that lodges in the Langhe is not going at once to Finale and Oneglia, to join the other part that is on the coast. I am writing about this to the Duke of Tursi, to make the galleys ready; and the Spaniards who are to embark will be moved forward to the Langhe. And the Grand Duke writes that his men and galleys would be ready on being told, and so will the engineer, and with that all that has to leave from here will be provided.
>
> In Menton and Roquebrune the lord is not pleased to receive *infantry*; but we shall make do without those places, using our own, which will give less cause for suspicion.

Some lines in clear follow, about that month's money, and the farewell. The postscript goes back to the signs:

> I kiss your hands for **the news you give me** *from* **Piedmont. The duke is preparing himself as much as he can, and Frenchmen will not be lacking if he has the means to pay them, even if the** *queen* **does not wish it.** They write to me from Turin that among the letters he took from Spain the other day he came upon a large pa[cket] in cipher that was on its way to you, and that he has offered his sec[retar]y a great reward if he puts it in clear.

In other words, the Duke of Savoy had intercepted an enciphered packet meant for Vivas himself and was paying to have it read. The next day, 9 March, Hinojosa came back to it in another letter, this time in clear (f. 67): “They would have little trouble in Turin in deciphering the king's dispatches, because the duke and others in Italy have His Majesty's general counter-cipher.”

## What is verified and what is not

- **Verified: the 1610 table is the one used in this letter.** With that table as it stands, 94.5% of the signs that have a value (1,238 of 1,310) can be read, and the result is continuous Spanish.
- **Verified: the new values.** Two other letters in the volume, from March 1615, use the same cipher and have a decipherment of the time beside them. The fifteen added values can be seen there, and so can the corrected one, 22: the 1610 table had it as *s*, seen only once, and it is *c* ([comparison](transcripcion/cotejo_con_descifrados.md)).
- **Verified: some signs stand for nothing.** They are the underlined ones and those with a large stroke above. The 1610 table did not say so.
- **Verified: the count.** Of 569 words, 525 are whole (526 in the first count: “mejorarán” comes out as “mejorran” with the table of 1610, as Dan Bourdeau saw). Of the other 44, twenty-six are partly hidden by the binding, which may also hide a few whole words; the rest have a doubtful sign, a slip by the cipher clerk, or a value supported only by the sentence. None of those is counted.
- **Inferred:** “count”, “infantry”, “queen” and “difficulty” (*inconveniente*). They are code words that occur once or twice. The two with a hook also fit the alphabetical order of their list, between 81 *invención* and 89 *Italia*.
- **Inferred: the date.** What can be seen is “Milán, a 8 d[…]”. It answers a letter of the 2nd and is bound between others of 25 February and 9 March 1615.
- **Inferred:** “the lord” of Menton and Roquebrune is the lord of Monaco, and “the queen” is the queen of France.
- **Not read:** the word `he`, in “the courier of this he”.
- **NOT VERIFIED:** no expert has reviewed the reading. The signs were copied by an AI model (Claude), with a second enlarged look; there is no independent copy.
- We have found no earlier reading of this letter.

## The key and the cipher system

It mixes four things. The numbers from 10 to 31 and from 71 to 89 are letters. Those from 32 to 70 are syllables in order: 32 *ra*, 33 *re*, 34 *ri*. Written syllables are read by changing the consonant: *xa* is “ca”, *Ja* is “da”, *na* is “la”. And there are whole words, some as invented syllables (*pun*, “marqués”) and others as numbers from 99 on, in alphabetical order.

The marks change the value. A cross above doubles the sign: 73 with a cross is “ll”, and `fer` with a cross, “que que”. A hook above leads to another list of words. A crossing stroke gives the feminine. Underlining, or a large stroke above, cancels the sign: it is there to mislead.

No mark: values from the 1610 table. In **bold**, those verified here. In *italics* with “?”, those inferred.

<!-- clave -->
| Letter | Signs |
|:---:|:---:|
| a | 80 · 81 · fa · **ga** · **ya** |
| b | 21 · 79 |
| c | **22** · 78 · mo |
| d | 77 |
| e | 82 · 83 · *fe?* · **ye** |
| f | 24 · 76 |
| g | 25 · 75 |
| h | **26** · 74 |
| i | 84 · 85 · fi · yi |
| j | 18 · mu |
| l | 27 · 73 |
| m | 28 · 72 |
| n | 29 · 71 |
| o | 86 · 87 · fo · yo |
| p | 10 · *30?* |
| r | 12 · 20 |
| s | 13 · 19 |
| t | 14 · ma |
| u | 88 · 89 · fu |
| x | 15 |
| y | 16 |
| z | 17 |

| Syllables | |
|:---:|:---:|
| 32-41 | 32 ra · 33 re · 34 ri · 35 ro · 36 ru · 37 sa · 38 se · 39 si · 40 so · 41 su |
| 42-51 | 42 ta · 43 te · 44 ti · 45 to · 46 tu · 47 pa · 48 pe · 49 pi · 50 po · 51 pu |
| 52-61 | 52 ga · **53** ge · 54 gi · 55 go · 56 gu · 57 fa · 58 fe · 59 fi · **60** fo · 61 fu |
| 62-70 | 62 cha · 65 cho · 67 as · 68 es · 69 is · 70 os |
| J… | Ja da · Je de · Ji di · Jo do · Ju du |
| b… | ba na · be ne · bi ni · bo no · bu nu |
| l… | la ma · le me · li mi · lo mo · lu mu |
| n… | na la · ne le · ni li · no lo · nu lu |
| p… | pe ya · pi ye · *po?* yo · pu yo |
| r… | ra ba · re be · ri bi · ro bo · ru bu |
| x… | xa ca · xe ce · xi ci · xo co · xu cu |

**Words:** 99 aunque · 101 aviso · 103 assi · 115 alguno · 115# alguna · 117 agora · 118 adelante · 124 bien · 135 bueno · 139 su alteza · 140 suspension · 141 su magestad · 146 sospecha · **149** siempre · 150 servicio · 151 señor · 158 saboya · 163# trata · **166** tiempo · 167 tanto · 170 tambien · 174 vuestra excelencia · **175** VS · 189 verdad · B para que · ben don francisco de castro · ble discurso · bri duque · cor roma · dan conviene · don correo · dor castigo · f prudencia · fan# engaña · far us · fel daño · fer que · fer# qui · fir que · fir# qui · fle embaxador · **fon** empresa · **for** que · ful dios · gil consejo · go como · *gol?* conde · gru consideracion · H proposicion · *he?* not read · hol carta · I platica · Jan dara · lan# ninguna · lasp mande · les nuncio · lin necesario · lin# necesaria · lis nuestro · lis# nuestra · lun nueva · **pa** de · pli lugar · plo luego · pra mente · **pre** mucho · pri muy · pru mismo · **pru#** misma · pun marques · V principe · x piamonte · xil dicho · xin despues · yan otro · yan# otra · **yel** Nápoles · yol opinion · yun ocasion · Z persona · Zal qual · Zel quanto · Zen rey de francia · Zi quando · Zil rey · *Zol?* reina.

**Numbers with a hook above (~):** **2~** 2 · 4~ 4 · 6~ 6 · 12~ esguizaro · 13~ españa · 14~ esperanza · **15~** 15 · 16~ estado · 18~ exercito · 22~ 22 · 24~ frances · 32~ fuerza · 37~ fuerte · 38~ francia · 39~ flandes · 52~ fundamento · **56~** galera · 66~ gente · 71~ hombre · 79~ inteligencia · 81~ invencion · *87~?* infante · *88~?* inconveniente · 89~ italia · 96~ licencia · 97~ libertad · 138~ español · 200~ 200.
<!-- /clave -->

## How it was done

1. Copy of the signs from the BNE viewer: [`transcripcion/cifra_v1.txt`](transcripcion/cifra_v1.txt).
2. The 1610 table plus the new values, each with its source: [`analisis/tabla_v1.tsv`](analisis/tabla_v1.tsv).
3. Reading and count by program: `python3 -I analisis/lectura.py .` ([count](resultados/recuento_v1.txt)).
4. Provenance of everything used: [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md).

## Credits

- Document: Biblioteca Nacional de España, Mss/1031, CC BY 4.0. The images were looked at in its viewer; none is reproduced here.
- Starting table: Brice Dudout, `targets/vivas1610`, in [Cyphersolver](https://github.com/dbourdeau/cyphersolver) (MIT).
- Work by coforfe with the help of Claude (Anthropic).
- Licence: code, MIT ([LICENSE](LICENSE)); texts, transcriptions and tables, CC BY 4.0 ([LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md)).

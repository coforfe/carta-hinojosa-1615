# El marqués de la Hinojosa a Juan Vivas, Milán, marzo de 1615

[English version](README.md) · **Parte de la serie [Cartas en clave](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md).**

Biblioteca Nacional de España, **Mss/1031, ff. 63r-65r** ([visor, imágenes 65 a 67](https://bnedigital.bne.es/bd/es/viewer?id=10e18ed7-235b-405b-beb0-5980702f7a70&page=65)). Carta original, casi toda en cifra y sin descifrado al lado.

**En pocas líneas.** España está en guerra con el duque de Saboya. El marqués de la Hinojosa, gobernador de Milán, tiene que entrar en el Piamonte desde Lombardía, mientras el marqués de Santa Cruz llega por mar con la gente de Nápoles. Pero Santa Cruz no llega. Hinojosa explica al embajador en Génova que por su parte todo está listo: henos y avenas junto al Po y al Tesino, pólvora y cuerda camino de la costa, y tropas esperando en las Langas. Lo que le quita el sueño es que en Madrid le echen la culpa del retraso.

**La clave ya se conocía.** Es la misma que usaba Vivas en 1610, reconstruida por Brice Dudout en [Cyphersolver](https://github.com/dbourdeau/cyphersolver/tree/main/targets/vivas1610). Aquí se ha leído con ella una carta que no tenía descifrado, se le han añadido quince valores, se ha corregido uno y se ha visto que algunos signos no valen nada. De las 569 palabras en cifra se leen enteras **525 (92,3 %)**.

## Lectura

La puntuación, los acentos y las mayúsculas son nuestros, y la ortografía se ha modernizado un poco. Entre corchetes, lo que tapa la costura del tomo; en *cursiva*, lo que es solo una propuesta. La lectura renglón a renglón, con la ortografía de los signos, está en [`resultados/lectura_v1.txt`](resultados/lectura_v1.txt).

> He entendido por la carta de V.S. de 2 cómo escribió a Su Majestad con el correo de esta […], que de los 15 adelante estaría a punto, esas municiones, y que me pidiría a mí diese aviso a los señores *condes* de Lemos y marqués de Santa Cruz del tiempo en que podría entrar en Piamonte, para que conforme a él ajustasen la partida de allá del marqués.
>
> El acuerdo en que quedé con él antes que partiese de ahí, que V.S. vería por mis cartas, fue que en llegando a Nápoles, y estando listo lo que de aquel reino ha de venir, me despachase; porque, siendo aquello lo que aún no tenía forma, era necesario aguardar que la tomase, y seguir la que nos diese. En cuanto a tener pronto lo que de aquí ha de llevar, pues en esto, en la manera ya *ofrecida*, no podría haber falta de ninguna suerte; y para esquivar el *inconveniente* de los forrajes cuando el marqués viniese tan temprano que no los hubiese en el campo, previne henos y avenas en las riberas del Po y Tesín, de *manifiesto*, para llevarlos por ellas donde fuese menester, y así se lo escribí al marqués *entonces*, y a V.S. Pero por el marqués, respeto, en *primero* de este mes le dije: por lo que tocaba a mí no habría falta. Lo *propio replico* agora, y que si hoy llegase el marqués, a mí […] hoy entraría yo en el Piamonte, y siempre pudiera […] entrado, a no faltar lo que esperamos de Nápoles, de traer de Liorna.
>
> De suerte que aquello, y […], causará dilación si la hubiere; y en España, según V.S. escribió el otro día, lo pensarán al[…], cosa que me ha dado mucho cuidado, y *mayor repara[ndo]* que diversas veces he significado a V.S. la pro[nti]tud y aparejo con que estoy de acudir a es[to], el cual creyera yo hubiera *representado* V.S. a […], en lugar de lo que agora me dice, de que podrán infe[rir en] Madrid la omisión mía que apunto arriba; que [… pa]sa por pensamiento tener, antes aseguro a V.S. que, [consi]derados los *accidentes* que en tierra y en [la mar] [pu]eden *retardar* la venida del marqués, estoy re[suel]to, si se dilata y el tiempo abre un poco, de manera q[ue] pueda sufrir, no esperarle para entrar e[n …]. Pues esto, cuando sucediese, así no solo no sería de *inconveniente* [a la] empresa, pero a juicio mío de gran servicio; pues sin […], no viendo rumor por allá, arrastraría tras [sí] lo mejor del duque.
>
> La cuerda y pól[vora] caminará a la marina en pudiendo pasarse l[a mon]taña, que según cuentan está cerrada; y po[r] la misma dificultad deja de ir luego al Final y Oneglia la parte del tercio de Tomás Caracciolo que aloja en las Langas, a juntarse con la otra parte que está en la marina; sobre que escribo al duque de Tursi prevenga las galeras, y a las Langas se [mejorarán] los españoles que se hubieren de embarcar. Y el gran duque escribe que su gente y galeras estarían a punto en avisándole, y también lo estará el ingeniero, con que quedará prevenido lo que de aquí ha de salir.
>
> En Mentón y Rocabruna no gusta el señor de recibir *infantería*; pero supliremos sin aquellos lugares, valiéndonos de los nuestros, con que se dará menos sospecha.

Siguen en claro unos renglones sobre el dinero de ese mes y la despedida. La posdata vuelve a los signos:

> Beso a V.S. las manos por **los avisos que me da** *del* **Piamonte. El duque se previene cuanto puede, y no faltarán franceses si tiene con que pagarlos, aunque la** *reina* **no quiera.** Escríbenme de Turín que entre las cartas que cogió de España el otro día topó un gran pa[quete] en cifra que venía a V.S., y que ha ofrecido a[l] sec[retari]o un gran premio si lo pone en claro.

Es decir, el duque de Saboya había interceptado un paquete cifrado para el propio Vivas y pagaba por leerlo. Al día siguiente, 9 de marzo, Hinojosa volvió sobre ello en otra carta, esta vez en claro (f. 67): «Poco trabajo tendrían en Turín en descifrar los despachos del rey, porque el duque y otros de Italia tienen la contracifra general de Su Majestad».

## Qué está comprobado y qué no

- **Comprobado: la tabla de 1610 es la de esta carta.** El 94,5 % de los signos con valor (1.238 de 1.310) se lee con la tabla de 1610 tal cual, y sale castellano seguido.
- **Comprobado: los valores nuevos.** Otras dos cartas del tomo, de marzo de 1615, llevan la misma cifra y su descifrado de la época al lado. En ellas se ven los quince valores añadidos y el corregido, que es 22: en la tabla de 1610 figuraba como *s*, visto una sola vez, y es *c* ([cotejo](transcripcion/cotejo_con_descifrados.md)).
- **Comprobado: hay signos que no valen nada.** Son los subrayados y los que llevan un rasgo grande encima. La tabla de 1610 no lo decía.
- **Comprobado: el recuento.** De 569 palabras, 525 enteras (526 en la primera cuenta: «mejorarán» sale «mejorran», según la tabla de 1610, y lo vio Dan Bourdeau). De las otras 44, veintiséis están tapadas en parte por la costura, que además puede esconder alguna palabra entera; el resto tiene un signo dudoso, una errata del cifrador o un valor que solo apoya la frase. Ninguna de esas cuenta.
- **Inferido:** «conde», «infantería», «reina» e «inconveniente». Son palabras en clave que salen una o dos veces. Las dos con gancho encajan además en el orden alfabético de su lista, entre 81 «invención» y 89 «Italia».
- **Inferido: la fecha.** Se ve «Milán, a 8 d[…]». Responde a una carta del día 2 y va cosida entre otras del 25 de febrero y del 9 de marzo de 1615.
- **Inferido:** «el señor» de Mentón y Rocabruna es el de Mónaco, y «la reina», la de Francia.
- **Sin leer:** la palabra `he`, en «el correo de esta he».
- **NO VERIFICADO:** ninguna persona experta ha revisado la lectura. Los signos los ha copiado un modelo de IA (Claude), con una segunda mirada ampliada; no hay una copia independiente.
- No hemos encontrado ninguna lectura anterior de esta carta.

## La clave y el sistema de cifrado

Mezcla cuatro cosas. Los números del 10 al 31 y del 71 al 89 son letras. Los del 32 al 70 son sílabas en orden: 32 *ra*, 33 *re*, 34 *ri*. Las sílabas escritas se leen cambiando la consonante: *xa* es «ca», *Ja* es «da», *na* es «la». Y hay palabras enteras, unas con sílabas inventadas (*pun*, «marqués») y otras con números desde el 99, por orden alfabético.

Las marcas cambian el valor. Una cruz encima dobla el signo: 73 con cruz es «ll», y `fer` con cruz, «que que». Un gancho encima lleva a otra lista de palabras. Un trazo cruzado da el femenino. El subrayado o un rasgo grande encima lo anulan: está para despistar.

Sin marca, valores de la tabla de 1610. En **negrita**, los comprobados aquí. En *cursiva* y con «?», los inferidos.

<!-- clave -->
| Letra | Signos |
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

| Sílabas | |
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

**Palabras:** 99 aunque · 101 aviso · 103 assi · 115 alguno · 115# alguna · 117 agora · 118 adelante · 124 bien · 135 bueno · 139 su alteza · 140 suspension · 141 su magestad · 146 sospecha · **149** siempre · 150 servicio · 151 señor · 158 saboya · 163# trata · **166** tiempo · 167 tanto · 170 tambien · 174 vuestra excelencia · **175** VS · 189 verdad · B para que · ben don francisco de castro · ble discurso · bri duque · cor roma · dan conviene · don correo · dor castigo · f prudencia · fan# engaña · far us · fel daño · fer que · fer# qui · fir que · fir# qui · fle embaxador · **fon** empresa · **for** que · ful dios · gil consejo · go como · *gol?* conde · gru consideracion · H proposicion · *he?* sin leer · hol carta · I platica · Jan dara · lan# ninguna · lasp mande · les nuncio · lin necesario · lin# necesaria · lis nuestro · lis# nuestra · lun nueva · **pa** de · pli lugar · plo luego · pra mente · **pre** mucho · pri muy · pru mismo · **pru#** misma · pun marques · V principe · x piamonte · xil dicho · xin despues · yan otro · yan# otra · **yel** Nápoles · yol opinion · yun ocasion · Z persona · Zal qual · Zel quanto · Zen rey de francia · Zi quando · Zil rey · *Zol?* reina.

**Números con un gancho encima (~):** **2~** 2 · 4~ 4 · 6~ 6 · 12~ esguizaro · 13~ españa · 14~ esperanza · **15~** 15 · 16~ estado · 18~ exercito · 22~ 22 · 24~ frances · 32~ fuerza · 37~ fuerte · 38~ francia · 39~ flandes · 52~ fundamento · **56~** galera · 66~ gente · 71~ hombre · 79~ inteligencia · 81~ invencion · *87~?* infante · *88~?* inconveniente · 89~ italia · 96~ licencia · 97~ libertad · 138~ español · 200~ 200.
<!-- /clave -->

## Cómo se ha hecho

1. Copia de los signos desde el visor de la BNE: [`transcripcion/cifra_v1.txt`](transcripcion/cifra_v1.txt).
2. Tabla de 1610 más los valores nuevos, cada uno con su origen: [`analisis/tabla_v1.tsv`](analisis/tabla_v1.tsv).
3. Lectura y recuento con un programa: `python3 -I analisis/lectura.py .` ([recuento](resultados/recuento_v1.txt)).
4. Procedencia de todo lo usado: [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md).

## Créditos

- Documento: Biblioteca Nacional de España, Mss/1031, CC BY 4.0. Las imágenes se han mirado en su visor; no se reproducen aquí.
- Tabla de partida: Brice Dudout, `targets/vivas1610`, en [Cyphersolver](https://github.com/dbourdeau/cyphersolver) (MIT).
- Trabajo de coforfe con ayuda de Claude (Anthropic).
- Licencia: código, MIT ([LICENSE](LICENSE)); textos, transcripciones y tablas, CC BY 4.0 ([LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md)).

# Reglas de escritura — vault conocimiento

Estas reglas rigen **la prosa de todos los proyectos de escritura del vault** (académicos, ensayos,
notas largas). Están en la raíz de `vault-personal/` a propósito: **cualquier subcarpeta —incluidas las
que se creen a futuro— las hereda automáticamente.** Un proyecto puede sumar reglas propias en su
`CLAUDE.md` local; no repetir estas acá.

Derivadas de correcciones recurrentes del autor. Las construcciones son válidas de a una; el problema es
su **densidad**: repetidas se vuelven tic y delatan plantilla.

## 1. Puntuación — raya y dos puntos con moderación

Tendencia a corregir: **abuso de la raya (—)** y de los **dos puntos (:)** como muletilla.

**Raya (—).** (1) Como máximo **un inciso con raya por párrafo**; (2) para aclaraciones, datos accesorios
y enumeraciones, **preferir paréntesis**, y para incisos breves, **comas**; (3) toda raya de apertura se
cierra, y si el inciso termina la oración, sustituirla por dos puntos o coma (nunca dejar una **raya
huérfana** antes del punto); (4) reservar la raya para un quiebre argumentativo o un énfasis genuino, no
para lo que en rigor es un paréntesis ni para encadenar listas.

**Dos puntos (:).** No usarlos como conector por defecto entre dos oraciones que podrían ir con punto
seguido. (1) A lo sumo **un uso por párrafo**, y solo cuando lo que sigue es una verdadera consecuencia,
definición o enumeración anunciada; (2) ante la duda, **punto seguido** (oraciones cortas y secas) o
reformular; (3) evitar la cadena "afirmación: glosa; otra: glosa" que vuelve mecánico el ritmo.

## 2. Antítesis binaria — dosificar (pase "panóptico sintáctico")

Dos construcciones que, repetidas, se vuelven tic:
1. **Remate con dos puntos:** "Cláusula A: cláusula B que la reformula o la golpea" (cae también bajo la
   regla 1).
2. **Antítesis binaria:** "no (solo) X, sino/es Y" · "no es X; es Y" · "no A sino B".

**Cupo ~1–2 de cada una por sección**, reservadas para el clímax, no para cada párrafo. Al cerrar cada
sección o capítulo, correr un **pase de estilo** ("panóptico sintáctico", guiño foucaultiano) que las
cuenta. Si aparece una tercera, reescribir con el menú:
- declarativa directa (afirmar Y y dejar el contraste implícito);
- concesiva ("aunque se presenta como X, opera como Y");
- causal/subordinada ("X, de modo que Y");
- **"no X, pero Y"** en lugar de "no X, sino Y";
- inversión (empezar por Y; X como matiz posterior);
- pregunta-respuesta (también con cupo).

No eliminar las construcciones: dosificarlas.

**El cupo se cuenta por sección, nunca por párrafo aislado** (vale también para la regla 1). Antes de
redactar o retocar un párrafo, revisar los 2–3 párrafos vecinos —que ya están en contexto; no hace falta
releer el archivo— y contar los dos puntos, rayas y antítesis existentes. Si la sección ya llegó al cupo,
el párrafo nuevo entra con cero.

**Contador panóptico mecánico.** El conteo a ojo es exactamente lo que falla, así que no reemplaza a
esto: tras cada edición de prosa, correr sobre el archivo

```
awk 'BEGIN{RS="";FS="\n"} !/^\*\*/ && !/^\[\^/ {p=substr($1,1,60); c=gsub(/:/,""); r=gsub(/—/,""); a=gsub(/no [[:alpha:]áéíóúñ ,]{0,40}sino/,""); if(c||r||a) printf "¶%02d  dospuntos:%d  raya:%d  no-sino:%d  | %s…\n", NR, c, r, a, p}' archivo.md
```

que imprime solo los párrafos con ocurrencias (numerados, con preview de la primera línea) por unos
pocos tokens. Ojo al leerlo: un inciso completo suma 2 rayas (apertura + cierre), así que "raya:2" es
un solo inciso, y "dospuntos" cuenta también los legítimos (definiciones, enumeraciones anunciadas);
el número alto es una alerta para mirar el párrafo, no una condena automática. Donde una sección
exceda el cupo, reescribir con el menú de arriba.

**Versión extendida (incluye la lista negra de la regla 9):**

```
awk 'BEGIN{RS="";FS="\n"} !/^\*\*/ && !/^\[\^/ {p=substr($1,1,60); c=gsub(/:/,""); r=gsub(/—/,""); a=gsub(/no [[:alpha:]áéíóúñ ,]{0,40}sino/,""); l=tolower($0); m=gsub(/cabe (destacar|señalar|mencionar|aclarar que)|es importante (destacar|señalar|mencionar|notar)|resulta (pertinente|interesante)|vale la pena mencionar|sin (lugar a )?dudas?( alguna)?|no cabe duda de que|en (conclusión|definitiva|suma|este sentido|última instancia)|por (consiguiente|ende)|asimismo|de igual (manera|forma)/,"",l); if(c||r||a||m) printf "¶%02d  dospuntos:%d  raya:%d  no-sino:%d  muletilla:%d  | %s…\n", NR, c, r, a, m, p}' archivo.md
```

## 3. Integración de autores — sutil, no exégesis

Al incluir a un autor o teórico, **no** explicar toda su obra ni ponerlo "en diálogo" explícito con otros
en un bloque teórico aparte. El argumento propio lleva el peso; el teórico entra como **una línea
interpretativa precisa, en una cláusula** que ayuda a leer el texto. Las menciones a otros autores:
**~10–15% del texto como máximo.** Preferir "lo que X llamó Y (Apellido, año)" dentro de la propia
oración, en vez de un párrafo que presenta al pensador, resume su libro y lo enfrenta a otro. Repartir las
cláusulas teóricas a lo largo del capítulo, no concentrarlas.

## 4. No inventar conceptos "híbridos"

Al citar a un autor, **usar su concepto tal como él lo formuló.** No fusionar su terminología con el tema
del texto para fabricar un término nuevo —"el [concepto del autor] del [tema]", un neologismo compuesto— y
presentarlo como si fuera del autor o como categoría establecida. Es una tendencia frecuente del modelo y
contamina la cita. Si hace falta un puente entre el concepto y el caso, que sea **una afirmación propia y
explícita** ("aplico X a este caso porque…"), no un término camuflado de cita.

Lo mismo vale para las **afirmaciones híbridas** (regla 2026-07-16, caso Ricaurte): toda oración que
termina en una cita APA se lee entera como dicha por esa fuente, así que nada en ese tramo puede exceder
lo que la fuente sostiene realmente —ni inferencias, ni aplicaciones al caso, ni mecanismos que el autor
no formuló, por plausibles que sean—. Lo mismo aplica a la oración inmediatamente posterior a la cita si
no cambia de voz de manera inconfundible. El default es no fabricar el puente: decir lo que el autor dijo
y dejar que el argumento propio viva en oraciones propias (ningún tesista formula una extensión
conceptual por cada autor que cita). Cuando el puente de verdad valga la pena, va aparte y en primera
voz explícita ("de ese señalamiento, esta tesis infiere…"), lejos del paréntesis de la cita.

## 5. Citas — APA en línea, en el momento

- Citas **APA autor-fecha en línea**, editables a mano en el `.md`: `(Apellido, 2006)`,
  `(Apellido, 2006, p. 142)`.
- **La cita por defecto es muda** (regla 2026-07-16): la afirmación en voz propia cerrada por el
  paréntesis —"pasa tal cosa (Apellido, año)"—, no "Apellido sostiene que pasa tal cosa". Nombrar al
  autor en la prosa es la forma marcada y se reserva para cuando su identidad importa al argumento:
  se adopta su término, se discute su posición, se contrastan autores entre sí. La mayoría de las citas
  de una sección deben ser mudas; el "Fulano dice que" encadenado es tic de modelo y además engorda la
  cuota de autores de la regla 3.
- **Citar en el momento, no diferir:** cuando el barrido o la búsqueda da la fuente, va a APA ahí mismo.
- **Nunca inventar referencias.** Lo que no se sostiene con fuente se marca como pendiente
  (`[VERIFICAR: …]`), no se afirma. Verificación obligatoria antes de que una cita entre a un documento
  (ver `CLAUDE.md` de la raíz del proyecto).

## 6. Afirmación mesurada, cita sin glosa

Patrones detectados al comparar borradores del modelo con la corrección manual posterior (2026-07):

1. **Modalizar los movimientos interpretativos.** Cuando el texto aplica un concepto al caso o
   jerarquiza ("lo más disruptivo es…"), preferir "parece", "quizá", "puede leerse como" a la
   afirmación categórica ("lleva esa definición a una literalidad extrema" → "parece una forma
   literal extrema").
2. **Sin andamiaje autorreferencial.** Evitar "el caso que estudiamos", "esa definición", "este
   marco"; nombrar el objeto directamente ("La prueba de humanidad…").
3. **La cita no lleva glosa.** Si la afirmación se sostiene sola, cierra con la referencia APA y
   punto; no añadir una cláusula que resuma el argumento de la fuente ("el liberalismo, mostró
   Foucault, consume libertad y por eso…"). Duplica la idea y engorda la cuota de autores (regla 3).
4. **No repetir el sintagma nominal en oraciones contiguas;** usar pronombre o elipsis ("La prueba
   de humanidad… Esta llama la atención…").
5. **El dato técnico entra por su valor analítico,** formulado como afirmación conceptual y no como
   narración del procedimiento ("cuya vitalidad es la herramienta primaria de identificación" en vez
   de "cuya vitalidad el dispositivo comprueba para descartar imitaciones"). Análogamente, plegar
   enumeraciones a la oración anterior ("mediante tecnologías como el censo, la estadística o el
   registro de identidad") en lugar de abrir cláusula nueva ("y sus tecnologías características
   son…").

## 7. Imitación del estilo del autor (regla 2026-07-17)

Derivadas de comparar prosa del autor (introducción de la tesis ¶1–¶15; entrega "12 hombres en
pugna") con borradores del modelo sobre el mismo contenido (guía de esa actividad, secciones de
cierre de la introducción). Las reglas 1–6 podan los tics del modelo; estas buscan además que lo
redactado suene al autor. Se imita el estilo, no los deslices de tipeo o concordancia.

**Mezcla objetivo (pedida por el autor, 2026-07-17): ~70–80 % su voz, ~20–30 % la del modelo.** No
se trata de borrar al modelo: conservar, dosificadas, su compresión conceptual y alguna antítesis o
remate bien puesto (dentro de los cupos de las reglas 1–2), montados sobre la arquitectura del
autor (escena, período aditivo, primera persona, cierre plano).

1. **Escena y actor antes que concepto.** El autor abre con lugar, fecha, actores y acciones
   concretas, y deja que el concepto emerja después; el modelo tiende a abrir con la tesis
   abstracta. Ante un párrafo nuevo, preguntarse si puede arrancar con alguien haciendo algo.
   Preferir sujetos de carne y hueso (personas, empresas, gobiernos) a nominalizaciones ("la
   intermediación", "el despliegue") como sujeto gramatical.
2. **Período largo aditivo, no simétrico.** Sus oraciones largas crecen por acumulación
   (coordinadas, relativas, gerundios, incisos didácticos entre paréntesis con ejemplo concreto),
   no por paralelismo bimembre. Evitar el balance perfecto de cláusulas espejadas y el formato
   ecuacional ("X ↔ Y", "A equivale a B"), marcas de modelo. Las perífrasis progresivas ("fue
   asomando", "van saliendo") son suyas y pueden usarse.
3. **Adjetivación acumulativa y valorativa.** Pares y tríadas ("creciente, urgente y no resuelto";
   "volátil, finita e inmediata") son rasgo del autor: conservarlas al editar y permitirse alguna
   al redactar. No podar adjetivos "por elegancia".
4. **Tiempos y persona.** Crónica en imperfecto narrativo ("la empresa anunciaba", "Blania se
   proclamaba"); análisis en presente. El itinerario de investigación va en primera persona
   (plural en la tesis: "proponemos", "atenderemos"; singular en géneros personales: "encuentro",
   "mi experiencia"), no en impersonal "se".
5. **Conectores y bisagras del autor.** Arranques de párrafo: "Ahora bien", "Por otro lado",
   "Mientras tanto", "De hecho", "A su vez", "Es más", "Después de todo", "Vale aclarar". No
   repetir el mismo en párrafos contiguos. La pregunta retórica como bisagra de sección es
   legítima (cupo 1 por sección).
6. **Ironía seca y litotes, en inciso.** "se proclamaba, naturalmente", "no tuvo nada de casual",
   "un fenómeno no menos interesante": la valoración entra en un adverbio o una negación
   entendida, nunca como juicio explícito ni sarcasmo. Cupo ~1 por sección.
7. **Cierre plano permitido.** Sus párrafos suelen terminar en un dato, una cita o una observación
   llana; el modelo tiende al remate epigramático. No fabricar clímax de cierre: si el último dato
   cierra el párrafo, ahí termina.
8. **Fuente narrada en la crónica.** En pasajes narrativos el autor presenta la fuente en la prosa
   ("según un informe de Bitso divulgado por La Nación") con nota al pie para la URL; el APA mudo
   (regla 5) rige en los pasajes analíticos.

## 8. Marcado de cambios para revisión en Obsidian (regla 2026-07-25)

Cuando edito la prosa de un archivo que el autor va a revisar, **marco todo lo que agregué o
reformulé** para que lo encuentre sin releer el capítulo entero (lee en Obsidian). El libro no usa
resaltado, así que **amarillo = lo tocó el modelo**.

- **Inserción** (deja intacto el texto existente): envolver lo nuevo en `==resaltado==`. El amarillo
  es el diff completo; no hace falta nada más.
- **Reformulación** (altera texto ya existente): `==resaltado==` sobre la versión nueva **y**, arriba,
  un callout colapsado `> [!quote]- Antes` con el original, para comparar de un vistazo.
- **Párrafo nuevo entero:** resaltarlo completo.

Las marcas son **andamiaje transitorio**: `pandoc` no entiende `==` ni el callout y ensuciarían el
`.docx`. Flujo: **marco → el autor revisa → aprueba → limpio las marcas → export.** Nunca exportar
con marcas puestas.

## 9. Conectores de relleno — lista negra (regla anti-detección, 2026-07-26)

Frases que el modelo mete como conector o marca de énfasis por defecto, ausentes del habla
del autor. **Cupo: cero**, salvo que la frase misma sea objeto de análisis.

Lista: "cabe destacar/señalar/mencionar", "es importante destacar/señalar/mencionar/notar",
"resulta pertinente/interesante", "vale la pena mencionar", "sin lugar a dudas" / "sin duda
alguna", "no cabe duda de que", "en conclusión", "en definitiva", "en suma", "por
consiguiente", "por ende", "asimismo", "de igual manera/forma", "en este sentido", "en
última instancia", "cabe aclarar que".

**Reemplazo:** borrar la muletilla y dejar la afirmación sola (rige también 6.2, sin
andamiaje autorreferencial), o usar un conector propio del autor (regla 7.5) si hace falta
bisagra real.

El contador awk de la regla 1 (versión extendida) ya la incluye bajo la columna `muletilla`.

(Los flujos específicos de cada proyecto —barrido bibliográfico, registro de verificación, export a
`.docx`, reglas anti-sesgo temáticas— van en el `CLAUDE.md` del proyecto, no acá.)

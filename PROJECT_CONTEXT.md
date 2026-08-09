# PROJECT_CONTEXT.md

Contrato vivo para el ciclo Claude↔Codex (graph-engineer) en este repo.
Namespaced por feature — cada cycle solo lee/escribe su propia sección.
Este archivo es andamiaje transitorio: se borra al final de IMPL, como ya
pasó con la feature anterior (ver git log, commits "SPEC:"/"IMPL:" previos).

## translate-to-english

### Quality gate
- mode: skipped
- command: skipped
- cwd: /home/denis/Documentos/proyectos_personales/writer-anti-ai
- provenance: user-confirmed opt-out — repo sin CI/package.json/linter (heredado de ciclos anteriores en este repo)
- resolution: user-confirmed
- definition sources: PROJECT_CONTEXT.md (user-confirmed opt-out)

### Qué es

Traducir la skill `anti-ai-writing-tics` completa al inglés: no solo la
prosa (SKILL.md, references/, README.md), sino también la **lógica de
detección real** del script, porque hoy busca literalmente palabras y
patrones en español. El repo es público (github.com/Ranteck/writer-anti-ai)
y se está promocionando en foros en inglés — la skill debe funcionar sobre
prosa en inglés, no solo estar traducida de nombre.

Al terminar, no debe quedar rastro de español en ningún archivo de
`anti-ai-writing-tics/` ni en `README.md` — ni en prosa, ni en comentarios
de código, ni en los labels de salida del script, ni en los fixtures de
test. Español queda completamente descartado, no es una opción bilingüe.

### Alcance (decidido por el usuario, no relitigar)

1. **`anti-ai-writing-tics/scripts/panopticon.py`** — el corazón del
   trabajo, no un simple find/replace de strings:
   - Los cuatro contadores pasan a detectar patrones en inglés:
     - `colons` (`:`) y `dashes` (`—` em dash) — estos son agnósticos de
       idioma, se mantienen igual.
     - El equivalente de "no...sino" para inglés: "not X, but Y" / "it's
       not X; it's Y" / "rather than X, Y". Diseñar el regex en inglés
       desde cero — el heurístico de ronda anterior que excluía "sino"
       como sustantivo (posesivo + sino) es específico del español y no
       aplica; hay que pensar qué ambigüedad tiene "but" en inglés (es
       mucho más común como conjunción neutra que "sino" en español, así
       que un regex ingenuo de "not...but" va a tener MUCHOS más falsos
       positivos — esto necesita diseño cuidadoso, no una traducción
       literal del regex español). Sugerencia de punto de partida: limitar
       la detección a construcciones más específicas y menos ambiguas como
       "not X, but rather Y", "it's not X; it's Y", "rather than X, Y" en
       vez de intentar capturar cualquier "not...but".
     - La lista negra de muletillas — traducir cada entrada a su
       equivalente real en inglés de escritura de IA (no traducción
       literal palabra por palabra; usar las muletillas de IA conocidas en
       inglés: "it's worth noting", "it's important to note", "in
       conclusion", "moreover", "furthermore", "additionally", "in this
       sense", "ultimately", "needless to say", "without a doubt",
       "arguably", etc. — investigar/decidir la lista equivalente, no
       forzar un mapeo 1:1 con la lista en español).
   - Los labels de salida (`dospuntos`, `raya`, `no-sino`, `muletilla`)
     pasan a inglés: `colons`, `dashes`, `not-but` (o el nombre que mejor
     represente el patrón elegido), `filler`.
   - Todos los docstrings, comentarios y mensajes de error/uso del script
     (incluyendo `argparse` help text y mensajes de `ValueError`) pasan a
     inglés.
   - La detección de frontmatter/headers/footnotes/code-spans/links (que es
     estructural, no dependiente de idioma) se mantiene igual.
   - Extensiones de archivo aceptadas (`.md`/`.txt`) sin cambios.

2. **`anti-ai-writing-tics/tests/`** — reescribir `fixtures/positive.md`,
   `fixtures/negative.md` y `expected-positive.txt` con casos equivalentes
   en inglés, cubriendo las mismas categorías de casos borde que ya se
   verificaron en la ronda de CRITIQUE anterior (URLs con `:` pegado, code
   spans/fenced blocks, links con destino, "but" como conjunción neutra que
   NO debe dispararse, headers excluidos, etc.) — la cobertura de tests no
   debe empeorar respecto a la versión en español, solo cambiar de idioma.

3. **`anti-ai-writing-tics/SKILL.md`** — traducir todo el cuerpo y
   frontmatter (la `description:` ya está en inglés, mantenerla pero
   revisarla por si conviene ajustarla ahora que el resto también está en
   inglés). Mantener exactamente la misma arquitectura (núcleo siempre
   activo + 3 submódulos condicionales), los mismos umbrales numéricos
   (>2 raya/dos-puntos combinados por sección, 1-2 antítesis, cupo cero
   muletillas), y las mismas secciones/orden.

4. **Los 4 `references/*.md`** — traducir completos, sin resúmenes ni
   recortes. Mantener los mismos ejemplos "antes/después" pero traducidos a
   inglés (no inventar ejemplos nuevos salvo que un ejemplo dependa de una
   construcción gramatical exclusiva del español, en cuyo caso reemplazarlo
   por un ejemplo equivalente en inglés que ilustre el mismo punto).

5. **`README.md`** de la raíz del repo — traducir completo.

6. **No cambiar el nombre de los archivos** (`nucleo-anti-tics.md`,
   `citas-academicas.md`, `perfil-de-voz.md`, `marcado-revision.md`,
   `panopticon.py`) — son nombres de archivo, no prosa; cambiarlos rompe
   referencias cruzadas sin necesidad real. Si Codex tiene una razón de
   peso para renombrarlos, debe consultarlo en CRITIQUE, no decidirlo solo.

7. **`PROJECT_CONTEXT.md`** (este archivo) se borra al final de IMPL, como
   ya se hizo en la feature anterior.

### Riesgo específico a vigilar en CRITIQUE

El regex de "not X, but Y" en inglés es la pieza de mayor riesgo de todo
este trabajo: "but" es una de las conjunciones más comunes del idioma, muy
distinta en frecuencia a "sino" en español. Un port literal del regex
español va a generar falsos positivos masivos. CRITIQUE debe probar el
regex elegido contra prosa real en inglés con "but" usado como conjunción
común (no como antítesis) y confirmar que no dispara constantemente.

### Criterios de "listo"

1. Cero texto en español en cualquier archivo de `anti-ai-writing-tics/` o
   `README.md` (grep de palabras clave en español como "el", "la", "de" no
   sirve por falsos positivos con inglés, pero sí sirve grep de eñes,
   tildes, y palabras inequívocamente españolas como "que", "para", "sino",
   "raya", "dospuntos").
2. El script corre limpio sobre los nuevos fixtures en inglés, con el mismo
   nivel de precisión (sin falsos positivos obvios) que tenía la versión en
   español después de sus 3 rondas de CRITIQUE/REFACTOR.
3. Los tests (`expected-positive.txt` vs. output real) pasan con diff
   vacío.
4. `python3 anti-ai-writing-tics/scripts/panopticon.py README.md` corrido y
   revisado.
5. Sin rutas absolutas `/home/denis/...`.
6. CRITIQUE sin hallazgos válidos pendientes, con foco especial en el
   regex de antítesis (ver sección de riesgo arriba).

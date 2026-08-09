# PROJECT_CONTEXT.md

Contrato vivo para el ciclo Claude↔Codex (graph-engineer) en este repo.
Namespaced por feature — cada cycle solo lee/escribe su propia sección.

## readme-cleanup

### Quality gate
- mode: skipped
- command: skipped
- cwd: /home/denis/Documentos/proyectos_personales/writer-anti-ai
- provenance: user-confirmed opt-out — repo sin CI/package.json/linter (heredado de la sección anti-ai-detection-writing)
- resolution: user-confirmed
- definition sources: PROJECT_CONTEXT.md (user-confirmed opt-out)

### Qué es

Dejar el repo `writer-anti-ai` como producto terminado: la skill
`anti-ai-writing-tics` (ya implementada, revisada y verificada en el ciclo
`anti-ai-detection-writing` de esta misma sección de arriba) más un
`README.md` de raíz. Se elimina el andamiaje de arranque que ya cumplió su
función.

### Alcance (decidido por el usuario, no relitigar)

1. **Borrar con `git rm`** (no `rm`, debe quedar en el índice) estos tres
   archivos de la raíz, en este orden — el último va al final porque este
   mismo archivo lo describe:
   - `CLAUDE.md` — reglas de escritura originales, ya destiladas en
     `anti-ai-writing-tics/references/`.
   - `CLAUDE (1).md` — config de homelab, sin relación con la skill.
   - `PROJECT_CONTEXT.md` (este archivo) — andamiaje del ciclo de
     construcción. Se borra al final de IMPL, después de escribir el README,
     para que el contrato quede disponible durante toda la implementación y
     solo desaparezca del working tree al cerrar (queda igual en el
     historial de git, commits `41f97bb`/`bd765b2` para los CLAUDE.md).

2. **Escribir `README.md`** en la raíz, en español, puramente práctico (sin
   narrar el proceso de construcción ni el ciclo Claude↔Codex). Debe cubrir,
   en este orden:
   - Título + una línea de qué es: skill que ayuda a escribir prosa
     académica y ensayística (papers, informes, briefs, borradores, notas
     largas) sin los tics reconocibles de texto generado por IA. Encuadre
     honesto: herramienta de calidad editorial sobre prosa propia, no
     promesa de evadir detectores (ver `anti-ai-writing-tics/SKILL.md:13,23-25`).
   - Instalación: `cp -r anti-ai-writing-tics ~/.claude/skills/`, activa en
     la siguiente sesión de Claude Code, sin dependencias (stdlib de
     Python 3 únicamente).
   - Cuándo se activa (parafraseando `SKILL.md:19-21`).
   - Qué reglas aplica: núcleo siempre activo (puntuación con cupo >2
     raya/dos-puntos conectores combinados por sección, antítesis binaria
     1-2 por sección, afirmaciones modalizadas sin andamiaje
     autorreferencial, cupo cero a muletillas) + submódulos condicionales
     (citas académicas, perfil de voz, marcado de revisión).
   - Estructura de archivos de la skill, una línea por archivo.
   - Uso de `scripts/panopticon.py`: comando básico, `--section-only N`,
     un ejemplo de salida REAL (correr el script contra
     `anti-ai-writing-tics/tests/fixtures/positive.md` y usar esa salida
     textual, no inventarla), cómo interpretarla (señal, no gate; exit 0
     con hallazgos, exit 2 solo si el archivo no existe o no es
     `.md`/`.txt`; encabezados fuera del conteo automático).
   - Cómo correr los tests (los dos comandos contra `tests/fixtures/`).
   - El propio README debe respetar las reglas que describe: cero
     muletillas de la lista negra, máximo 1-2 antítesis binarias, cupo de
     puntuación razonable. No es aceptable un README que viole las reglas
     de la skill que documenta.

3. **No tocar nada dentro de `anti-ai-writing-tics/`** salvo que aparezca un
   error real al verificar los comandos del README.

4. **Un solo commit** con el borrado + el README juntos.

### Criterios de "listo"

1. La raíz del repo contiene únicamente `README.md` y `anti-ai-writing-tics/`
   (más directorios no versionados como `.serena/`, que no son parte de este
   trabajo).
2. Los tres comandos documentados en el README (instalación, panopticon,
   tests) se ejecutaron de verdad y el output coincide con lo escrito en el
   README — no hay comandos ni salidas inventadas.
3. `python3 anti-ai-writing-tics/scripts/panopticon.py README.md` corrido y
   revisado — no hace falta cero hallazgos, pero los que aparezcan deben
   tener función real (enumeración, ejemplo), no ser tics sin revisar.
4. Sin rutas absolutas `/home/denis/...` en el README.
5. Sin referencias a `CLAUDE.md`, `CLAUDE (1).md` ni al proceso de
   construcción/Codex en el README.
6. CRITIQUE sin hallazgos válidos pendientes.

## anti-ai-detection-writing

### Quality gate
- mode: skipped
- command: skipped
- cwd: /home/denis/Documentos/proyectos_personales/writer-anti-ai
- provenance: user-confirmed opt-out — repo sin CI/package.json/linter, contenido principalmente markdown + un script bash único
- resolution: user-confirmed
- definition sources: PROJECT_CONTEXT.md (user-confirmed opt-out)

### Qué es

Una Claude Code **skill** instalable y reutilizable (no un port 1:1 del
`CLAUDE.md` de este vault) que ayuda a escribir o editar prosa (académica,
ensayo, notas largas) reduciendo los rasgos que delatan texto generado por
IA — repetición estructural, muletillas, tics de puntuación, exégesis de
citas, remates epigramáticos — y que opcionalmente puede imitar la voz de
un autor de referencia.

Nombre propuesto: `anti-ai-writing-tics` (Codex puede proponer alternativas
en IMPL si tiene una mejor justificada; debe quedar en kebab-case, sin
espacios, descriptivo del propósito real — no vender "undetectable AI" como
feature de evasión, es una herramienta de calidad de prosa).

### Alcance (decidido por el usuario, no relitigar)

**Núcleo genérico, siempre activo** (aplica a cualquier prosa, sin asumir
autor de referencia):
- Densidad de puntuación como tic (raya —, dos puntos :): cupo por sección,
  no por párrafo aislado.
- Antítesis binaria dosificada ("no X, sino Y" / "no es X; es Y"): cupo
  ~1-2 por sección con menú de reformulación (declarativa directa, concesiva,
  causal/subordinada, "no X, pero Y", inversión, pregunta-respuesta).
- Afirmación mesurada: modalizar movimientos interpretativos propios, evitar
  andamiaje autorreferencial ("el caso que estudiamos", "esta sección"), no
  repetir el mismo sintagma nominal en oraciones contiguas.
- Lista negra de muletillas de IA ("cabe destacar", "es importante señalar",
  "sin lugar a dudas", "en conclusión/definitiva/suma", "por
  consiguiente/ende", "asimismo", "de igual manera/forma", "en este
  sentido", "en última instancia", etc.) — cupo cero salvo que la frase sea
  objeto de análisis explícito.

**Sub-módulos activables según tipo de texto** (el usuario o el contexto
del pedido decide si aplican; no se fuerzan siempre):
- **Citas/fuentes académicas**: integración sutil de autores (no exégesis,
  ~10-15% del texto máximo en menciones), prohibición de conceptos
  "híbridos" (fusionar terminología de un autor con el tema propio como si
  fuera suya), cita muda por defecto (afirmación propia + `(Apellido, año)`,
  sin "Fulano sostiene que" salvo que la identidad del autor importe al
  argumento), la cita no lleva glosa que resuma el argumento de la fuente,
  nunca inventar referencias (marcar `[VERIFICAR: …]` si no hay fuente).
- **Perfil de voz opcional** (imitación de estilo de autor): se activa solo
  si el usuario define un perfil de voz o pega texto de referencia de un
  autor. Mix objetivo configurable, default 70-80% voz del autor / 20-30%
  aporte del modelo. Patrones a extraer del texto de referencia y aplicar:
  apertura por escena/actor concreto vs. concepto abstracto, tipo de período
  (aditivo vs. simétrico), adjetivación característica, tiempos verbales y
  persona gramatical, conectores/bisagras recurrentes del autor, recursos de
  ironía/litote, si cierra en remate o en dato llano.
- **Marcado de cambios para revisión** (útil en Obsidian u otros editores
  markdown con soporte `==resaltado==`): envolver inserciones en
  `==texto==`; para reformulaciones, agregar un callout colapsado
  `> [!quote]- Antes` con el original arriba del resaltado. Documentar que
  es andamiaje transitorio: limpiar antes de exportar/publicar.

**Fuera de alcance de esta skill** (no implementar): nada relacionado con
evadir detectores de IA de forma engañosa en contextos donde el usuario no
sea el autor legítimo del texto (plagio académico, suplantación). La skill
asume que el usuario es el autor/editor legítimo mejorando su propia prosa.

### Estructura de archivos

```
anti-ai-writing-tics/
├── SKILL.md                    (obligatorio, <500 líneas)
├── scripts/
│   └── panopticon.sh           (o .py — Codex decide en IMPL cuál es más
│                                 mantenible/portable; ver interfaz abajo)
└── references/
    ├── nucleo-anti-tics.md     (reglas siempre activas, detalle + ejemplos)
    ├── citas-academicas.md     (sub-módulo citas/fuentes, solo si aplica)
    ├── perfil-de-voz.md        (sub-módulo imitación de autor, solo si aplica)
    └── marcado-revision.md     (sub-módulo ==resaltado==, solo si aplica)
```

**Qué va en el cuerpo de SKILL.md vs. en references/:**
- SKILL.md: descripción/triggering, resumen operativo del núcleo genérico
  (con ejemplos breves), cuándo activar cada sub-módulo, cómo invocar el
  script, criterios de "listo" (checklist de cierre de sección). Debe ser
  autosuficiente para el 80% de los casos sin tener que abrir un reference.
- references/*.md: detalle completo de cada sub-módulo (ejemplos extensos,
  menú de reformulación completo, lista negra completa de muletillas) —
  se cargan solo cuando el sub-módulo aplica. Referenciados explícitamente
  desde SKILL.md con una frase de cuándo leerlos.

### Interfaz del script de conteo (panopticon)

Generalización del one-liner awk de `CLAUDE.md` (reglas 1 y 9). Debe:

- Aceptar un path a un archivo `.md`/`.txt` como argumento posicional.
- Operar por párrafo (registros separados por línea en blanco, como el
  `awk` original con `RS=""`), ignorando líneas que son headers markdown
  (`^#`), notas al pie (`^\[\^`) o metadata/frontmatter.
- Contar por párrafo: ocurrencias de `:`, `—` (y opcionalmente `–`/`--` si
  se decide tratarlas igual), instancias del patrón "no ... sino" (regex
  tolerante a tildes/ñ), y ocurrencias de la lista negra de muletillas
  (case-insensitive).
- Imprimir **solo** los párrafos con al menos una ocurrencia, numerados
  (línea o índice de párrafo), con preview de las primeras ~60 caracteres,
  y un conteo por categoría — igual que el output actual del awk
  (`¶NN  dospuntos:N  raya:N  no-sino:N  muletilla:N  | preview…`).
- Debe ser standalone: sin rutas hardcodeadas al vault, sin asumir estar en
  `writer-anti-ai/`. Debe correr con un simple `./panopticon.sh archivo.md`
  o `python panopticon.py archivo.md` desde cualquier directorio.
- Flags mínimos a soportar: `--section-only` o rango de líneas (opcional,
  para escanear solo los últimos N párrafos, ya que la regla es "por
  sección", no todo el archivo) — Codex puede proponer el diseño exacto de
  flags en IMPL, pero el comportamiento default sin flags es escanear el
  archivo completo.
- Exit code 0 siempre que corra bien (no es un linter que falla el build;
  es una herramienta de señal, no un gate). Falla (exit ≠ 0) solo en error
  real (archivo no existe, no legible).

### Criterios de "listo para producto"

1. `SKILL.md` con frontmatter válido (`name`, `description` — description
   con framing "pushy" para que triggeree bien: menciona explícitamente
   "escribir sin que se note que es IA", "reducir tics de IA en la
   escritura", "sonar más humano", "prosa académica", etc.)
2. Script de conteo ejecutable, probado manualmente contra al menos un
   archivo `.md` de ejemplo con casos positivos y negativos de cada
   categoría (raya, dos puntos, no-sino, muletillas), y contra un archivo
   sin ninguna ocurrencia (debe imprimir vacío o "sin hallazgos", no
   basura).
3. Los 4 references/*.md existen, están completos (no placeholders), y
   SKILL.md los referencia correctamente con guía de cuándo leer cada uno.
4. Ningún path hardcodeado a `/home/denis/...` ni a este vault en ningún
   archivo de la skill.
5. Instalable: puede copiarse a `~/.claude/skills/anti-ai-writing-tics/`
   (o el nombre final) y quedar operativa sin pasos adicionales de setup.
6. CRITIQUE de Codex sin findings válidos pendientes (ver ciclo DEBATE).

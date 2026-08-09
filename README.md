# Anti-AI Writing Tics

Skill para mejorar prosa académica y ensayística, incluidos papers, informes,
briefs, borradores y notas largas, mediante la revisión de tics reconocibles de
texto generado por IA. Es una herramienta de calidad editorial para prosa propia
y no promete evadir detectores.

## Instalación

```bash
cp -r anti-ai-writing-tics ~/.claude/skills/
```

La skill queda activa en la siguiente sesión de Claude Code. No tiene
dependencias externas y usa únicamente la biblioteca estándar de Python 3.

## Cuándo se activa

Se activa al redactar o editar prosa académica, ensayística o extensa. También
interviene en pedidos de reescritura, mejora de tono, una voz más humana o
reducción de rasgos asociados con escritura generada por IA.

## Reglas que aplica

El núcleo permanece activo en cada trabajo.

- Revisa por sección la puntuación con función conectora. Más de dos rayas y dos
  puntos combinados son una señal para evaluar su función.
- Reserva las antítesis binarias para uno o dos contrastes justificados por
  sección.
- Ajusta la certeza de cada afirmación a la evidencia disponible y elimina el
  andamiaje autorreferencial.
- Aplica cupo cero a las muletillas incluidas en la lista negra.

Tres submódulos se cargan cuando el texto los necesita.

- Citas académicas para integrar fuentes, atribuir conceptos y marcar datos que
  requieren verificación.
- Perfil de voz cuando existe una muestra o una definición explícita del estilo.
- Marcado de revisión para mostrar inserciones y reformulaciones antes de
  preparar una versión publicable.

## Estructura

- `anti-ai-writing-tics/SKILL.md` define la activación, el flujo operativo y los
  criterios de cierre.
- `anti-ai-writing-tics/scripts/panopticon.py` analiza señales visibles por
  párrafo.
- `anti-ai-writing-tics/references/nucleo-anti-tics.md` desarrolla las reglas
  permanentes y la lista negra.
- `anti-ai-writing-tics/references/citas-academicas.md` guía la integración y
  verificación de fuentes.
- `anti-ai-writing-tics/references/perfil-de-voz.md` describe cómo extraer y
  aplicar un perfil estilístico.
- `anti-ai-writing-tics/references/marcado-revision.md` establece el protocolo
  para cambios visibles y su limpieza.
- `anti-ai-writing-tics/tests/fixtures/positive.md` reúne casos que deben generar
  hallazgos.
- `anti-ai-writing-tics/tests/fixtures/negative.md` contiene prosa sin señales
  detectables.
- `anti-ai-writing-tics/tests/expected-positive.txt` guarda la salida esperada
  del fixture positivo.

## Uso de Panopticon

Desde la raíz del repositorio, el análisis completo se ejecuta así.

```bash
python3 anti-ai-writing-tics/scripts/panopticon.py anti-ai-writing-tics/tests/fixtures/positive.md
```

La salida real para ese archivo es la siguiente.

```text
¶03  dospuntos:1  raya:2  no-sino:1  muletilla:1  | No era una ruptura, sino un ajuste: el argumento cambió —co…
¶05  dospuntos:0  raya:0  no-sino:0  muletilla:1  | En definitiva, la tercera muestra permite revisar otra mule…
¶08  dospuntos:0  raya:0  no-sino:1  muletilla:0  | No es una excepción; es una consecuencia del método.
¶09  dospuntos:0  raya:0  no-sino:1  muletilla:0  | No fue su sino, sino su decisión.
¶10  dospuntos:1  raya:0  no-sino:0  muletilla:0  | Ver (): conclusión importante que sigue.
```

Para limitar el análisis a los últimos `N` párrafos de contenido, se usa esta
variante.

```bash
python3 anti-ai-writing-tics/scripts/panopticon.py --section-only N documento.md
```

Cada línea señala un párrafo que merece revisión y muestra los conteos por
categoría. Los hallazgos orientan una lectura editorial y no actúan como gate.
Una ejecución válida devuelve código 0 aunque encuentre señales. El código 2 se
reserva para errores de uso (argumentos inválidos o faltantes) o de lectura del
archivo (no existe, extensión inválida, no se puede leer o decodificar). Los
encabezados quedan fuera del conteo automático y requieren revisión manual.

## Tests

Los dos fixtures se verifican desde la raíz con estos comandos.

```bash
diff -u anti-ai-writing-tics/tests/expected-positive.txt <(python3 anti-ai-writing-tics/scripts/panopticon.py anti-ai-writing-tics/tests/fixtures/positive.md)
test -z "$(python3 anti-ai-writing-tics/scripts/panopticon.py anti-ai-writing-tics/tests/fixtures/negative.md)"
```

Ambos terminan con código 0 y no imprimen salida cuando el resultado coincide
con lo esperado.

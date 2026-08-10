# Anti-AI Writing Tics

A Claude Code skill for academic and essayistic prose — papers, reports, briefs,
drafts, and long notes. It removes the recognizable automatisms of AI-generated
text while preserving precision and voice. This is an editorial quality tool for
prose you are entitled to edit, and it makes no promise about evading detectors.

## Installation

```bash
cp -r anti-ai-writing-tics ~/.claude/skills/
```

The skill becomes active in the next Claude Code session. There are no external
dependencies; the script uses only the Python 3 standard library.

## When it activates

The skill triggers when you write or edit academic, essayistic, or other
long-form prose. It also responds to requests such as "rewrite this section,"
"improve the tone," "make it sound more human," or "keep it from sounding
AI-generated."

## Rules it applies

### Always active

- **Punctuation with a deliberate allowance.** Within a single section, more
  than two connective em dashes and colons combined are a signal to review the
  passage. Enumerations and quotations do not count toward that threshold, which
  genre and length adjust. The count guides an editorial reading rather than
  imposing a limit.
- **Rationed binary antithesis.** Constructions like "not X, but rather Y" are
  reserved for one or two contrasts per section that genuinely organize the
  argument. The rest get rephrased as direct statement, concession, or cause.
- **Claims calibrated to evidence.** Interpretive moves get qualified,
  verifiable observations stay direct, and self-referential scaffolding such as
  "this section will show" comes out.
- **No filler phrases.** A blacklist covers "delve into," "it's worth noting,"
  "moreover," "underscore," and roughly two dozen more. They are allowed only
  when they are themselves the object of analysis.

### Loaded on demand

- **Academic citations** activate when the text carries a bibliography,
  quotations, or attributions. The module favors silent citation, refuses to
  merge a source's terminology with the subject at hand, and marks missing
  bibliographic data as `[VERIFY: …]` instead of inventing it.
- **Voice profile** activates only when you supply a writing sample or an
  explicit style definition. It extracts observable regularities and applies
  them without copying distinctive phrases.
- **Revision markup** activates when you want to approve changes before they
  land. Insertions appear in `==highlighting==` and reformulations in collapsed
  callouts, all of it stripped before the publishable version.

## Structure

```text
anti-ai-writing-tics/
├── SKILL.md                      activation, workflow, completion criteria
├── references/
│   ├── anti-tics-core.md         permanent rules and the filler blacklist
│   ├── academic-citations.md     source integration and verification
│   ├── voice-profile.md          extracting and applying a style profile
│   └── revision-markup.md        visible changes and their cleanup
├── scripts/
│   └── panopticon.py             per-paragraph signal counter
└── tests/
    ├── fixtures/positive.md      cases that should produce findings
    ├── fixtures/negative.md      prose with no detectable signals
    └── expected-positive.txt     expected output for the positive fixture
```

## Using Panopticon

Point the script at any `.md` or `.txt` file:

```bash
python3 anti-ai-writing-tics/scripts/panopticon.py document.md
```

To scan only the last `N` content paragraphs:

```bash
python3 anti-ai-writing-tics/scripts/panopticon.py --section-only 5 document.md
```

Running it against the bundled positive fixture prints one line per flagged
paragraph:

```text
¶03  colons:1  dashes:2  not-but:1  filler:1  | It was not a rupture, but rather an adjustment: the argumen…
¶05  colons:0  dashes:0  not-but:0  filler:1  | Ultimately, the third sample provides another filler phrase…
¶08  colons:0  dashes:0  not-but:1  filler:0  | It is not an exception; it is a consequence of the method.
¶09  colons:0  dashes:0  not-but:1  filler:0  | Rather than a flaw, this was a deliberate decision.
```

Those are the first four of several; the full expected output lives in
`anti-ai-writing-tics/tests/expected-positive.txt`.

Each column counts one class of signal in that paragraph.

| Column | Counts |
|---|---|
| `colons` | Colon characters, whatever their function |
| `dashes` | Em dashes |
| `not-but` | Binary antithesis constructions |
| `filler` | Blacklisted phrases |

### Reading the results

Only paragraphs with findings get printed, so silence means the text is clean.
The counts mark passages worth a second look and never act as a gate; do not
chase zero colons or zero em dashes, since density and function matter more than
the raw number. The antithesis matches for semicolons and sentence-opening
constructions are heuristic and can miss or overfire on borderline cases.

Headings are excluded from the automatic count, so colons in titles need a
manual pass.

A valid run exits with code 0 even when it reports findings. Code 2 is reserved
for usage errors (invalid or missing arguments) and file-reading errors (the
file does not exist, has an unsupported extension, or cannot be read or
decoded).

## Tests

Verify both fixtures from the repository root:

```bash
diff -u anti-ai-writing-tics/tests/expected-positive.txt <(python3 anti-ai-writing-tics/scripts/panopticon.py anti-ai-writing-tics/tests/fixtures/positive.md)
test -z "$(python3 anti-ai-writing-tics/scripts/panopticon.py anti-ai-writing-tics/tests/fixtures/negative.md)"
```

Both commands exit with code 0 and print nothing when the result matches the
expectation.

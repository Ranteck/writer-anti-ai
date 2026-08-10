# Anti-AI Writing Tics

A skill for improving academic and essayistic prose, including papers, reports,
briefs, drafts, and long notes, by reviewing recognizable tics associated with
AI-generated text. It is an editorial quality tool for original prose and does
not promise detector evasion.

## Installation

```bash
cp -r anti-ai-writing-tics ~/.claude/skills/
```

The skill becomes active in the next Claude Code session. It has no external
dependencies and uses only the Python 3 standard library.

## When it activates

It activates when writing or editing academic, essayistic, or other long-form
prose. It also applies to requests for rewrites, tone improvements, a more human
voice, or fewer traits associated with AI-generated writing.

## Rules it applies

The core remains active for every task.

- It reviews punctuation with a connective function by section. More than two
  combined em dashes and colons are a signal to evaluate their function.
- It reserves binary antitheses for one or two justified contrasts per section.
- It matches the certainty of each claim to the available evidence and removes
  self-referential scaffolding.
- It applies a zero allowance to blacklisted filler phrases.

Three submodules load when the text needs them.

- Academic citations integrate sources, attribute concepts, and mark details
  that require verification.
- Voice profile applies when a sample or an explicit style definition exists.
- Revision markup displays insertions and reformulations before preparing a
  publishable version.

## Structure

- `anti-ai-writing-tics/SKILL.md` defines activation, the operating workflow,
  and completion criteria.
- `anti-ai-writing-tics/scripts/panopticon.py` analyzes visible signals by
  paragraph.
- `anti-ai-writing-tics/references/nucleo-anti-tics.md` develops the permanent
  rules and blacklist.
- `anti-ai-writing-tics/references/citas-academicas.md` guides source integration
  and verification.
- `anti-ai-writing-tics/references/perfil-de-voz.md` explains how to extract and
  apply a stylistic profile.
- `anti-ai-writing-tics/references/marcado-revision.md` establishes the protocol
  for visible changes and their cleanup.
- `anti-ai-writing-tics/tests/fixtures/positive.md` collects cases that should
  produce findings.
- `anti-ai-writing-tics/tests/fixtures/negative.md` contains prose with no
  detectable signals.
- `anti-ai-writing-tics/tests/expected-positive.txt` stores the expected output
  for the positive fixture.

## Using Panopticon

From the repository root, run the complete analysis as follows.

```bash
python3 anti-ai-writing-tics/scripts/panopticon.py anti-ai-writing-tics/tests/fixtures/positive.md
```

The actual output for that file is:

```text
¶03  colons:1  dashes:2  not-but:1  filler:1  | It was not a rupture, but rather an adjustment: the argumen…
¶05  colons:0  dashes:0  not-but:0  filler:1  | Ultimately, the third sample provides another filler phrase…
¶08  colons:0  dashes:0  not-but:1  filler:0  | It is not an exception; it is a consequence of the method.
¶09  colons:0  dashes:0  not-but:1  filler:0  | Rather than a flaw, this was a deliberate decision.
¶10  colons:1  dashes:0  not-but:0  filler:0  | See (): an important conclusion follows.
¶11  colons:0  dashes:0  not-but:0  filler:1  | The report boasts impressive numbers without identifying th…
¶12  colons:0  dashes:0  not-but:0  filler:1  | The next section will delve into the surviving corresponden…
¶13  colons:0  dashes:0  not-but:0  filler:1  | This framework claims to unlock the potential of the archiv…
¶14  colons:0  dashes:0  not-but:2  filler:0  | It was not a rupture, but rather an adjustment, and not a c…
¶15  colons:0  dashes:0  not-but:1  filler:0  | It is not negligence; it is strategy.
¶16  colons:0  dashes:0  not-but:0  filler:1  | Her findings underscored a pattern nobody had previously de…
¶17  colons:0  dashes:0  not-but:1  filler:0  | It was not a rupture but rather an adjustment.
¶18  colons:0  dashes:0  not-but:1  filler:0  | This is not negligence; it is strategy.
¶19  colons:0  dashes:0  not-but:1  filler:0  | It’s not a coincidence; it’s a pattern.
¶20  colons:0  dashes:0  not-but:1  filler:0  | This is not negligence; it is, in fact, strategy.
¶21  colons:0  dashes:0  not-but:1  filler:0  | It's not a fluke; it's a trend.
```

To limit the analysis to the last `N` content paragraphs, use this variant.

```bash
python3 anti-ai-writing-tics/scripts/panopticon.py --section-only N document.md
```

Each line identifies a paragraph worth reviewing and shows its counts by
category. Findings guide an editorial reading and do not act as a gate. A valid
run returns code 0 even when it finds signals. Code 2 is reserved for usage
errors (invalid or missing arguments) or file-reading errors (the file does not
exist, has an invalid extension, or cannot be read or decoded). Headings are
excluded from the automatic count and require manual review.

## Tests

Verify both fixtures from the repository root with these commands.

```bash
diff -u anti-ai-writing-tics/tests/expected-positive.txt <(python3 anti-ai-writing-tics/scripts/panopticon.py anti-ai-writing-tics/tests/fixtures/positive.md)
test -z "$(python3 anti-ai-writing-tics/scripts/panopticon.py anti-ai-writing-tics/tests/fixtures/negative.md)"
```

Both commands finish with code 0 and print no output when the result matches the
expectation.

---
name: anti-ai-writing-tics
description: >-
  This skill should be used proactively whenever the user asks to write or edit
  academic, essay, or other long-form prose. It helps produce prose that does
  not sound generic or AI-written, reduce AI writing tics, and make writing
  sound more human, even when the user does not explicitly request this skill
  by name.
---

# Anti-AI Writing Tics

Improve original or legitimately editable prose without promising detector
evasion. Remove recognizable automatisms, preserve precision, and sustain a
voice suited to the text's purpose.

## Activation and boundaries

Activate the core whenever writing or editing academic, essayistic, or other
long-form prose. Apply it as well to requests such as “rewrite this section,”
“improve the tone,” “make it sound more human,” or “keep it from sounding
AI-generated.”

Treat “more human” as an editorial objective. Vary syntactic choices, remove
prefabricated formulas, and adjust the strength of claims. Do not guarantee
results against detectors or optimize text to deceive them.

Refuse production intended for academic plagiarism or impersonation. Offer
transparent editing, citation help, outlining, feedback, or explanation instead.
Assume legitimate authorship unless there are clear signs to the contrary.

## Operating workflow

1. Identify genre, reader, length, thesis, and explicit constraints.
2. Determine whether citations, a voice profile, or revision markup are needed.
3. Write or edit with the anti-tics core active from the first draft.
4. Review by section, not as a sum of isolated paragraphs.
5. Run Panopticon when a file is available and examine every finding in context;
   treat its counts as signals, never as a gate.
6. Deliver clean text or temporary markup according to the request.

## Anti-tics core: always active

### Discipline punctuation

Manage colons and em dashes with a deliberate allowance per section. Do not
reset the allowance in every paragraph or insert an em dash to add automatic
emphasis to every aside. Prefer a period, comma, parentheses, or a new sentence
when it expresses the logical relationship better.

As a default rule, treat more than two combined uses of em dashes and colons
with a connective function within one section as a signal to review and
rephrase. Do not count necessary enumerations or quotations toward that
threshold. Adjust it for length and genre; it is an editorial signal, not an
absolute limit.

Avoid sequences that turn every paragraph into an announcement followed by an
explanation:

```text
Weak: The problem is clear: the category —as it is usually defined— falls short.
Better: The usual definition of the category does not cover this case.
```

### Ration binary antithesis

Limit constructions such as “not X, but rather Y,” “it's not X; it's Y,” and
“rather than X, Y” to one or two per section. Reserve them for contrasts that
actually organize the argument. Rephrase the others through direct statement,
concession, cause, subordination, a neutral “not X, but Y” reservation,
inversion, or question and answer.

```text
Weak: It is not an exception, but rather a consequence of the method.
Direct: It is a consequence of the method.
Concessive: Although it seems exceptional, it follows from the method.
```

### Calibrate claims

Qualify interpretive moves when the evidence does not warrant certainty with
verbs such as “suggests,” “supports a reading,” “seems to indicate,” or “can be
interpreted as.” State verifiable observations directly. Avoid both grandiosity
and defensive piles of “perhaps,” “might,” and “in some way.”

Remove unnecessary self-referential scaffolding such as “the case we study” or
“this section will show.” State the content instead of announcing it. Watch for
the same noun phrase repeated in adjacent sentences; use an unambiguous pronoun,
ellipsis, or a genuine reformulation.

### Apply a zero allowance to filler phrases

Remove “additionally,” “all things considered,” “arguably,” “as a matter of
fact,” “boasts,” “consequently,” “delve into,” “furthermore,” “in conclusion,”
“in summary,” “in this context,” “in this sense,” “in today's fast-paced
world,” “it's crucial to note,” “it's important to note,” “it's worth noting,”
“it's worth mentioning,” “moreover,” “navigate the complexities of,” “needless
to say,” “overall,” “pivotal,” “to conclude,” “to summarize,” “underscore” or
“underscores,” “unlock the potential,” “ultimately,” and “without a doubt.” This
list includes the equivalent forms written with “it is.” Allow them only when
they are the explicit object of analysis.

Do not replace one filler phrase with another. Reconstruct the concrete
relationship between sentences: cause, contrast, continuity, example,
consequence, or a plain close.

Read `references/nucleo-anti-tics.md` when reviewing a long section, resolving
uncertain cases, choosing a reformulation, or consulting the complete blacklist.

## Conditional submodules

### Academic citations and sources

Activate when the text uses a bibliography, quotations, notes, or attributions.
Keep mentions of authors to roughly 10-15% of the text at most, unless the genre
requires a literature review. Prefer a silent citation: state the claim and add
`(Surname, year)`. Name the author in the sentence only when the author's
identity or position is part of the argument.

Do not merge a source's terminology with the subject at hand as if the hybrid
concept belonged to that source. Do not mechanically gloss every citation. Do
not invent bibliographic data; insert `[VERIFY: pending detail or source]`.

Read `references/citas-academicas.md` whenever this submodule is active.

### Voice profile

Activate only when the user defines a profile or provides a reference text.
Extract concrete or abstract openings, sentence structure, adjectival density,
tense and person, transitions, irony or litotes, and type of ending. By default,
use a rough mix of 70-80% observed traits and 20-30% editorial intervention;
accept another proportion if requested.

Imitate high-level patterns without copying distinctive phrases. Ask for or mark
the need for a larger sample when the evidence is insufficient.

Read `references/perfil-de-voz.md` whenever this submodule is active.

### Revision markup

Activate when the user requests tracked changes or wants to approve edits, or
when the destination is a renderer compatible with `==highlighting==`. Wrap
insertions in `==highlighting==`. For a reformulation, place the original in a
collapsed callout and the new version below it:

```markdown
> [!quote]- Before
> Original text.

==Rewritten text.==
```

Treat markup as temporary scaffolding and remove it before publication or
export. Read `references/marcado-revision.md` when this mode is requested.

## Panopticon

Run it from any directory with Python 3:

```bash
python /path/to/skill/scripts/panopticon.py document.md
```

Scan only the last `N` content paragraphs with:

```bash
python /path/to/skill/scripts/panopticon.py --section-only N document.md
```

Interpret a line of output as follows:

```text
¶03  colons:1  dashes:2  not-but:1  filler:1  | Preview…
```

Review only the paragraphs printed. Do not mechanically pursue zero colons or
zero em dashes; evaluate their density and function within the section. A
successful run returns code 0 even when it reports findings and prints nothing
when the text is clean. The script excludes headings; review colons in titles
manually alongside the rest of the section. Its semicolon and sentence-opening
antithesis matches are heuristic and can under- or over-fire on borderline
cases, so they remain signals rather than gates.

## Per-section completion criteria

- Confirm that the argument advances without empty announcements or an
  automatic epigrammatic close.
- Review whether the section contains more than two combined connective em
  dashes and colons, excluding enumerations and quotations, and adjust that
  advisory threshold for the genre.
- Keep at most one or two justified binary antitheses.
- Match certainty and modality to the available evidence.
- Remove blacklisted filler phrases and adjacent noun-phrase repetitions.
- Verify every source or keep `[VERIFY: …]` markers visible.
- Apply a voice profile only with a sufficient sample and without copying
  wording.
- Remove callouts and `==highlights==` before the publishable version.

## Resources

- `references/nucleo-anti-tics.md`: detailed diagnosis, the complete
  reformulation menu, the blacklist, and examples for the always-active core.
- `references/citas-academicas.md`: source integration, attribution,
  verification, and conceptual errors when working with sources.
- `references/perfil-de-voz.md`: method for extracting and applying a voice
  profile.
- `references/marcado-revision.md`: protocol for insertions, replacements, and
  cleanup of Markdown markup.
- `scripts/panopticon.py`: portable per-paragraph counter.

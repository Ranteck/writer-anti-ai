# Revision markup

Activate this module when the user needs to inspect changes in Markdown,
especially in Obsidian. Maintain a visible correspondence between original and
replacement without turning the working document into the final version.

## Conventions

### Insertions

Wrap only the new text:

```markdown
The archive preserves ==two indexes prepared at different times==.
```

Do not highlight an entire paragraph when only one clause changed. Include
punctuation inside the highlight only when it is also part of the insertion.

### Reformulations

Place the original in a collapsed callout immediately before the new version:

```markdown
> [!quote]- Before
> In this sense, it is important to note that the archive is not neutral, but
> rather constitutes a fundamental mediation.

==Cataloging decisions determine which documents a search can retrieve.==
```

Preserve the exact wording in the callout, including errors and punctuation. Do
not use ellipses to hide a modified portion. For originals that span several
paragraphs, repeat `>` on every line and preserve an empty quoted line:

```markdown
> [!quote]- Before
> First original paragraph.
>
> Second original paragraph.

==First new paragraph.==

==Second new paragraph.==
```

### Pure deletions

Use a callout without a replacement when approving the deletion matters:

```markdown
> [!quote]- Before — proposed deletion
> In conclusion, it is worth noting what has already been stated.
```

If the user only asks for a revised version with visible changes, avoid filling
the document with callouts for articles, commas, or typographic corrections.
Group microedits with the corresponding substantive reformulation.

## Workflow

1. Keep a recoverable copy or history of the original outside the markup.
2. Apply callouts to substantive replacements and `==…==` to insertions.
3. Leave unchanged context unmarked.
4. Explain global decisions outside the document only when they help the review.
5. Obtain approval or resolve comments.
6. Generate a clean copy for export.

Do not nest highlights inside callouts or callouts inside complex lists when the
renderer does not support them. In Markdown tables, show the original and change
outside the table or use a separate review table.

## Compatibility

`==highlighting==` is a common extension, not part of basic Markdown. Preserve
it when the editor renders it or the user requests it. If the destination does
not support it, agree on another convention, such as HTML comments or a diff,
without changing it silently.

The `> [!quote]-` callout depends on Obsidian's renderer. In a generic editor it
will appear as a readable blockquote, but it may not be collapsible.

## Cleanup for publication

Remove the scaffolding in this order:

1. Delete all `> [!quote]- Before` blocks and their quoted lines.
2. Remove only the `==` delimiters, preserving the text inside them.
3. Search for remaining `[!quote]` markers, “Before” headings, and unmatched
   `==` pairs.
4. Review spaces and paragraph breaks created by deleting callouts.
5. Run Panopticon on the clean version.

Example:

```markdown
<!-- revision -->
> [!quote]- Before
> Additionally, the catalog orders the consultations.

==The catalog also determines the order of consultations.==

<!-- publishable -->
The catalog also determines the order of consultations.
```

## Checklist

- Verify that every callout contains the exact original.
- Highlight only new or reformulated material.
- Avoid excessive markup for mechanical corrections.
- Confirm compatibility with the destination editor.
- Deliver a clean version when the text will be exported or published.
- Search for and remove all temporary scaffolding from the clean copy.

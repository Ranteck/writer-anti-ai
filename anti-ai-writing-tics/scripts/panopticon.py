#!/usr/bin/env python3
"""Report visible AI-writing tics by Markdown or plain-text paragraph."""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path


FILLER_PATTERNS = (
    r"additionally",
    r"all\s+things\s+considered",
    r"arguably",
    r"as\s+a\s+matter\s+of\s+fact",
    r"boast(?:s|ed|ing)?",
    r"consequently",
    r"delv(?:e|es|ed|ing)\s+into",
    r"furthermore",
    r"in\s+conclusion",
    r"in\s+summary",
    r"in\s+this\s+context",
    r"in\s+this\s+sense",
    r"in\s+today(?:'|’)s\s+fast-paced\s+world",
    r"it(?:'|’)s\s+crucial\s+to\s+note",
    r"it(?:'|’)s\s+important\s+to\s+note",
    r"it(?:'|’)s\s+worth\s+noting",
    r"it(?:'|’)s\s+worth\s+mentioning",
    r"it\s+is\s+crucial\s+to\s+note",
    r"it\s+is\s+important\s+to\s+note",
    r"it\s+is\s+worth\s+noting",
    r"it\s+is\s+worth\s+mentioning",
    r"moreover",
    r"navigat(?:e|es|ed|ing)\s+the\s+complexities\s+of",
    r"needless\s+to\s+say",
    r"overall",
    r"pivotal",
    r"to\s+conclude",
    r"to\s+summarize",
    r"underscor(?:e|es|ed|ing)",
    r"unlock(?:s|ed|ing)?\s+the\s+potential",
    r"ultimately",
    r"without\s+a\s+doubt",
)

FILLER_RE = re.compile(
    r"(?<!\w)(?:" + "|".join(FILLER_PATTERNS) + r")(?!\w)",
    re.IGNORECASE | re.UNICODE,
)
# A generic ``not ... but`` pattern is intentionally excluded. In English,
# ``but`` commonly coordinates ordinary clauses ("not perfect, but useful"),
# so treating every such pair as binary antithesis creates frequent false
# positives. These branches target more explicitly corrective constructions.
# The semicolon and sentence-opening ``rather than`` branches are deliberately
# heuristic: borderline unrelated facts and fronted preferences require review.
# Asymmetric semicolon subjects can flag unrelated possessive contrasts.
# Only ``that is,`` is excluded as a reformulation marker on the semicolon branch;
# comma continuations after the other right-hand copulas remain eligible.
# Optional-comma ``but rather`` can flag metalinguistic mentions of the phrase.
# ``Rather than`` is counted only at a paragraph or strong-clause boundary;
# after a lexical verb it usually expresses an ordinary preference.
# The ``but rather`` branch stops at that marker because its trailing clause is
# not evidence and consuming it can hide a second antithesis in the paragraph.
ANTITHESIS_PATTERN = (
    r"(?:"
    r"(?<!\w)not(?!\w)[^.!?;\n]{1,160}?,?\s*"
    r"but\s+rather(?!\s+than\b)"
    r"|(?<!\w)(?:it|this|that)(?:(?:'|’)s|\s+(?:is|was))\s+not(?!\w)"
    r"[^.!?;\n]{1,160};\s*(?:(?:it|this)(?:(?:'|’)s|\s+(?:is|was))|that(?:(?:'|’)s|\s+was)|that\s+is(?!\s*,))(?!\w)"
    r"|(?:^|[.!?;:]\s+)(?:[\"'“‘(]\s*)?rather\s+than(?!\w)"
    r"[^.!?,;\n]{1,160},\s*(?=\w)"
    r")"
)
ANTITHESIS_RE = re.compile(
    ANTITHESIS_PATTERN,
    re.IGNORECASE | re.UNICODE,
)
HEADER_RE = re.compile(r"^\s*#")
FOOTNOTE_RE = re.compile(r"^\s*\[\^")
FENCE_RE = re.compile(r"^\s*```")
MARKDOWN_LINK_RE = re.compile(
    r"!?\[([^\]\n]*)\]\((?:[^()\n]|\([^()\n]*\))*\)"
)
RAW_URL_RE = re.compile(r"\bhttps?://[^\s<>]+", re.IGNORECASE)
URL_TRAILING_PUNCTUATION = ":;,.!?"
URL_CLOSING_DELIMITERS = {")": "(", "]": "["}
INLINE_CODE_RE = re.compile(r"``[^\n]*?``|`[^`\n]*`")


@dataclass(frozen=True)
class Paragraph:
    index: int
    text: str


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Count colons, em dashes, binary antitheses, and filler phrases "
            "by paragraph. Print only paragraphs with findings."
        )
    )
    parser.add_argument(
        "--section-only",
        type=positive_int,
        metavar="N",
        help="analyze only the last N content paragraphs",
    )
    parser.add_argument("file", type=Path, help=".md or .txt file")
    return parser.parse_args()


def positive_int(raw: str) -> int:
    try:
        value = int(raw)
    except ValueError as error:
        raise argparse.ArgumentTypeError("N must be a positive integer") from error
    if value < 1:
        raise argparse.ArgumentTypeError("N must be a positive integer")
    return value


def frontmatter_line_indexes(lines: list[str]) -> set[int]:
    """Return zero-based indexes for a complete YAML frontmatter at file start."""
    if not lines or lines[0].lstrip("\ufeff").strip() != "---":
        return set()
    for index in range(1, len(lines)):
        if lines[index].strip() in {"---", "..."}:
            return set(range(index + 1))
    return set()


def source_blocks(lines: list[str]) -> list[list[tuple[int, str]]]:
    blocks: list[list[tuple[int, str]]] = []
    current: list[tuple[int, str]] = []
    for line_number, line in enumerate(lines, start=1):
        if line.strip():
            current.append((line_number, line))
        elif current:
            blocks.append(current)
            current = []
    if current:
        blocks.append(current)
    return blocks


def strip_fenced_code_blocks(text: str) -> str:
    """Remove triple-backtick blocks while preserving surrounding line breaks."""
    visible_lines: list[str] = []
    inside_fence = False
    for line in text.splitlines(keepends=True):
        if FENCE_RE.match(line):
            inside_fence = not inside_fence
            visible_lines.append("\n" if line.endswith("\n") else "")
        elif inside_fence:
            visible_lines.append("\n" if line.endswith("\n") else "")
        else:
            visible_lines.append(line)
    return "".join(visible_lines)


def visible_markdown_text(text: str) -> str:
    """Keep prose visible to a reader, not code or link destinations."""
    without_destinations = MARKDOWN_LINK_RE.sub(r"\1", text)
    without_urls = RAW_URL_RE.sub(preserve_url_trailing_punctuation, without_destinations)
    return INLINE_CODE_RE.sub("", without_urls)


def preserve_url_trailing_punctuation(match: re.Match[str]) -> str:
    """Discard a raw URL but return adjacent closing prose punctuation."""
    raw_url = match.group(0)
    trailing_start = len(raw_url)
    while trailing_start:
        final_char = raw_url[trailing_start - 1]
        if final_char in URL_TRAILING_PUNCTUATION:
            trailing_start -= 1
            continue
        opener = URL_CLOSING_DELIMITERS.get(final_char)
        candidate = raw_url[:trailing_start]
        if opener is not None and candidate.count(final_char) > candidate.count(opener):
            trailing_start -= 1
            continue
        break
    return raw_url[trailing_start:]


def content_paragraphs(text: str) -> list[Paragraph]:
    lines = text.splitlines()
    frontmatter = frontmatter_line_indexes(lines)
    paragraphs: list[Paragraph] = []

    for paragraph_index, block in enumerate(source_blocks(lines), start=1):
        included = [
            line
            for line_number, line in block
            if line_number - 1 not in frontmatter
            and not HEADER_RE.match(line)
            and not FOOTNOTE_RE.match(line)
        ]
        normalized = " ".join(" ".join(included).split())
        normalized = " ".join(visible_markdown_text(normalized).split())
        if normalized:
            paragraphs.append(Paragraph(paragraph_index, normalized))

    return paragraphs


def preview(text: str, width: int = 60) -> str:
    if len(text) <= width:
        return text
    return text[: width - 1].rstrip() + "…"


def report(paragraph: Paragraph) -> str | None:
    colon_count = paragraph.text.count(":")
    dash_count = paragraph.text.count("—")
    antithesis_count = len(ANTITHESIS_RE.findall(paragraph.text))
    filler_count = len(FILLER_RE.findall(paragraph.text))
    if not any((colon_count, dash_count, antithesis_count, filler_count)):
        return None
    return (
        f"¶{paragraph.index:02d}  colons:{colon_count}  dashes:{dash_count}  "
        f"not-but:{antithesis_count}  filler:{filler_count}  "
        f"| {preview(paragraph.text)}"
    )


def read_input(path: Path) -> str:
    if path.suffix.lower() not in {".md", ".txt"}:
        raise ValueError("the file must have a .md or .txt extension")
    if not path.is_file():
        raise FileNotFoundError(f"file does not exist or is not a regular file: {path}")
    return path.read_text(encoding="utf-8")


def main() -> int:
    args = parse_args()
    try:
        text = read_input(args.file)
    except (OSError, UnicodeError, ValueError) as error:
        print(f"panopticon: {error}", file=sys.stderr)
        return 2

    paragraphs = content_paragraphs(strip_fenced_code_blocks(text))
    if args.section_only is not None:
        paragraphs = paragraphs[-args.section_only :]

    for paragraph in paragraphs:
        finding = report(paragraph)
        if finding is not None:
            print(finding)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

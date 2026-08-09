#!/usr/bin/env python3
"""Report visible AI-writing tics by Markdown or plain-text paragraph."""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path


FILLER_PATTERNS = (
    r"a\s+modo\s+de\s+conclusi[oó]n",
    r"a\s+modo\s+de\s+resumen",
    r"asimismo",
    r"cabe\s+destacar",
    r"cabe\s+mencionar",
    r"conviene\s+destacar",
    r"conviene\s+se[nñ]alar",
    r"de\s+igual\s+forma",
    r"de\s+igual\s+manera",
    r"en\s+conclusi[oó]n",
    r"en\s+definitiva",
    r"en\s+este\s+sentido",
    r"en\s+[uú]ltima\s+instancia",
    r"en\s+suma",
    r"es\s+importante\s+destacar",
    r"es\s+importante\s+mencionar",
    r"es\s+importante\s+se[nñ]alar",
    r"no\s+cabe\s+duda",
    r"por\s+consiguiente",
    r"por\s+ende",
    r"resulta\s+fundamental\s+destacar",
    r"resulta\s+fundamental\s+se[nñ]alar",
    r"sin\s+lugar\s+a\s+dudas",
    r"vale\s+la\s+pena\s+destacar",
    r"vale\s+la\s+pena\s+se[nñ]alar",
)

FILLER_RE = re.compile(
    r"(?<!\w)(?:" + "|".join(FILLER_PATTERNS) + r")(?!\w)",
    re.IGNORECASE | re.UNICODE,
)
# "Sino" can also be a noun; this heuristic avoids treating an immediately
# determined noun ("su sino", "el sino") as a binary antithesis signal.
SINO_NOT_IMMEDIATELY_DETERMINED = (
    r"(?<!\bsu\s)(?<!\bmi\s)(?<!\btu\s)"
    r"(?<!\bnuestro\s)(?<!\bnuestra\s)"
    r"(?<!\bvuestro\s)(?<!\bvuestra\s)"
    r"(?<!\bel\s)(?<!\bla\s)(?<!\blos\s)(?<!\blas\s)"
    r"(?<!\w)sino(?!\w)"
)
NO_SINO_PATTERN = (
    r"(?:"
    r"(?<!\w)no(?!\w)"
    r"[^.!?;\n]{0,160}?"
    + SINO_NOT_IMMEDIATELY_DETERMINED
    + r"|(?<!\w)no\s+es(?!\w)[^.!?;\n]{1,160};\s*"
    + r"es(?!\w)(?!\s+(?:decir|que)(?!\w))"
    + r")"
)
NO_SINO_RE = re.compile(
    NO_SINO_PATTERN,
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
            "Cuenta dos puntos, rayas, construcciones no...sino y muletillas "
            "por párrafo. Sólo imprime párrafos con hallazgos."
        )
    )
    parser.add_argument(
        "--section-only",
        type=positive_int,
        metavar="N",
        help="analiza sólo los últimos N párrafos de contenido",
    )
    parser.add_argument("file", type=Path, help="archivo .md o .txt")
    return parser.parse_args()


def positive_int(raw: str) -> int:
    try:
        value = int(raw)
    except ValueError as error:
        raise argparse.ArgumentTypeError("N debe ser un entero positivo") from error
    if value < 1:
        raise argparse.ArgumentTypeError("N debe ser un entero positivo")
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
    no_sino_count = len(NO_SINO_RE.findall(paragraph.text))
    filler_count = len(FILLER_RE.findall(paragraph.text))
    if not any((colon_count, dash_count, no_sino_count, filler_count)):
        return None
    return (
        f"¶{paragraph.index:02d}  dospuntos:{colon_count}  raya:{dash_count}  "
        f"no-sino:{no_sino_count}  muletilla:{filler_count}  "
        f"| {preview(paragraph.text)}"
    )


def read_input(path: Path) -> str:
    if path.suffix.lower() not in {".md", ".txt"}:
        raise ValueError("el archivo debe tener extensión .md o .txt")
    if not path.is_file():
        raise FileNotFoundError(f"no existe o no es un archivo: {path}")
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

#!/usr/bin/env python3
"""Audit English, Hindi, or Hinglish text for Wikipedia WP:AISIGNS and AI translationese tells."""

from __future__ import annotations

import argparse
import math
import re
import sys
from pathlib import Path
from typing import NamedTuple


class Finding(NamedTuple):
    """Represents a single detected AI writing tell."""

    category: str
    line_num: int
    match: str
    suggestion: str


ENGLISH_AI_PATTERNS: list[tuple[str, str, str]] = [
    (
        "EN Buzzword",
        r"\b(delve|delves|delving|tapestry|testament|underscores?|showcase[sd]?|pivotal|watershed|vibrant|intricate|realm|beacon|foster(?:s|ed|ing)?|embark(?:s|ed|ing)?|ever-evolving|revolutionary|groundbreaking)\b",
        "Replace AI cliché with a plain, concrete verb or noun.",
    ),
    (
        "EN Copula Avoidance",
        r"\b(serves as|stands as|functions as|marks a turning point|boasts a)\b",
        "Use direct verbs like 'is', 'has', 'was', or 'runs'.",
    ),
    (
        "EN Negative Parallelism",
        r"\b(not just .{1,45}[—,\-]+\s*(?:it(?:'s| is)|they(?:'re| are)|we(?:'re| are))|far from being just)\b",
        "Cut the formulaic contrast; state the core point directly.",
    ),
    (
        "EN Superficial -ing Tail",
        r",\s+(highlighting|underscoring|reflecting|demonstrating|showcasing|solidifying|paving the way)\b",
        "Remove tacked-on participle commentary or split into a concrete fact.",
    ),
    (
        "EN Puffery / Weasel",
        r"\b(some experts believe|widely regarded as|critics argue|nestled in the heart of|in today's digital landscape|challenges and future prospects)\b",
        "Name the actual source or replace hype with verifiable specifics.",
    ),
    (
        "EN Summary Crutch",
        r"(?:^|[.!?]\s+)(in conclusion|to summarize|overall|in summary)\b[,:]?",
        "End on your last concrete point instead of a generic summary cue.",
    ),
    (
        "Chatbot Wrapper",
        r"^\s*(certainly!|sure!|here is a\b|i hope this helps|let me know if you need)",
        "Strip conversational AI assistant preamble/outro.",
    ),
]

HINDI_AI_PATTERNS: list[tuple[str, str, str]] = [
    (
        "HI Translationese (Role/Testament)",
        r"(महत्वपूर्ण भूमिका निभाता है|महत्वपूर्ण भूमिका निभाती है|महत्वपूर्ण भूमिका|इस बात का प्रमाण है|मील का पत्थर साबित|तेज़ी से बदलते परिदृश्य)",
        "Use direct Hindi: 'अहम हिस्सा है', 'बड़ा असर डालता है', 'इससे दिखता है'.",
    ),
    (
        "HI Translationese (Deep Dive / Calque)",
        r"(गहराई से समझते हैं|गहराई से जानें|दिमाग में रखें|सफलता की कुंजी)",
        "Use natural phrasing: 'बारीकी से देखते हैं', 'ध्यान रखें'.",
    ),
    (
        "HI Mechanical Connectors",
        r"(?:^|[।!?]\s+)(इसके अलावा|दूसरी ओर|परिणामस्वरूप|अंततः|संक्षेप में कहें तो|निष्कर्ष के तौर पर|निष्कर्ष\s*:)",
        "Replace stacked essay transitions with causal flow ('लेकिन', 'इसलिए', 'साथ ही') or end naturally.",
    ),
    (
        "HI Negative Parallelism",
        r"(न केवल .{1,60} बल्कि .{1,60} भी)",
        "Avoid repeating 'न केवल... बल्कि' in every paragraph; state directly.",
    ),
    (
        "HI Bookish Sanskritized Verbs",
        r"(आवश्यकता है|प्रदान करता है|प्रदान करती है|समाधान करना|सुनिश्चित करता है)",
        "For scripts/blogs prefer natural Khari Boli: 'ज़रूरत है', 'देता है', 'हल करना'.",
    ),
]


def split_sentences(text: str) -> list[str]:
    """Split English/Hindi prose into non-empty sentences for rhythm analysis."""
    cleaned = re.sub(r"^#+\s+.*$", "", text, flags=re.MULTILINE)
    cleaned = re.sub(r"`[^`]*`", "", cleaned)
    parts = re.split(r"[.!?।]+\s*", cleaned.strip())
    return [p.strip() for p in parts if len(p.split()) >= 2]


def compute_burstiness(sentences: list[str]) -> tuple[float, float, int, int]:
    """Return (mean_words, std_dev, min_words, max_words) across sentences."""
    if not sentences:
        return (0.0, 0.0, 0, 0)
    lengths = [len(s.split()) for s in sentences]
    mean = sum(lengths) / len(lengths)
    variance = sum((n - mean) ** 2 for n in lengths) / len(lengths)
    return (mean, math.sqrt(variance), min(lengths), max(lengths))


def scan_formatting(lines: list[str]) -> list[Finding]:
    """Check for structural AI tells: em-dash spam and inline-header bullet lists."""
    findings: list[Finding] = []
    em_dash_count = sum(line.count("—") for line in lines)
    if em_dash_count >= 4:
        findings.append(
            Finding(
                "Formatting (Em-Dash Density)",
                1,
                f"{em_dash_count} em dashes found",
                "Trim em dashes to occasional asides; use commas, periods, or parentheses.",
            )
        )

    inline_header_bullets = [
        (idx, line.strip()[:50])
        for idx, line in enumerate(lines, start=1)
        if re.match(r"^\s*[-*•]\s+\*\*[^*]+:\*\*", line)
    ]
    if len(inline_header_bullets) >= 3:
        first_line, sample = inline_header_bullets[0]
        findings.append(
            Finding(
                "Formatting (Inline-Header Bullets)",
                first_line,
                f"{len(inline_header_bullets)}x '- **Label:**' items (e.g. {sample}...)",
                "Convert formulaic bold-label bullets into cohesive paragraphs where prose fits.",
            )
        )
    return findings


def audit_text(text: str) -> tuple[list[Finding], tuple[float, float, int, int], int]:
    """Scan text for English/Hindi AI tells, formatting patterns, and sentence burstiness."""
    lines = text.splitlines()
    findings: list[Finding] = []

    for line_num, line in enumerate(lines, start=1):
        for category, pattern, suggestion in ENGLISH_AI_PATTERNS:
            for match in re.finditer(pattern, line, flags=re.IGNORECASE):
                findings.append(Finding(category, line_num, match.group(0), suggestion))
        for category, pattern, suggestion in HINDI_AI_PATTERNS:
            for match in re.finditer(pattern, line):
                findings.append(Finding(category, line_num, match.group(0), suggestion))

    findings.extend(scan_formatting(lines))
    sentences = split_sentences(text)
    stats = compute_burstiness(sentences)
    return findings, stats, len(sentences)


def main() -> int:
    """CLI entrypoint for auditing a text or markdown draft."""
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(
        description="Audit English, Hindi, or Hinglish drafts for Wikipedia WP:AISIGNS & AI translationese tells."
    )
    parser.add_argument("file", type=Path, help="Path to .txt or .md file to audit")
    args = parser.parse_args()

    if not args.file.is_file():
        print(f"Error: file not found: {args.file}", file=sys.stderr)
        return 2

    text = args.file.read_text(encoding="utf-8")
    findings, (mean, std_dev, min_len, max_len), sentence_count = audit_text(text)

    print(f"=== Script Humanize Audit: {args.file.name} ===")
    print(
        f"Sentences: {sentence_count} | Avg length: {mean:.1f} words | "
        f"Burstiness (StdDev): {std_dev:.1f} (min {min_len}, max {max_len})"
    )
    if sentence_count >= 4 and std_dev < 4.5:
        print(
            "[Rhythm Warning] Low sentence-length variation (uniform AI cadence). "
            "Mix short 3-7 word punches with longer sentences."
        )

    if not findings:
        print("Result: CLEAN — zero matched AI pattern clusters.")
        return 0

    print(f"\nFound {len(findings)} potential AI tell(s):")
    for item in findings:
        print(f"  L{item.line_num:<3} [{item.category}] '{item.match}' -> {item.suggestion}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())

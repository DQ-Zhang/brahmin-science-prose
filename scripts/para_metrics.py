"""Paragraph-level CONTENT measures: the part that cannot be faked by adding tics.

Rationale (derived from the paragraph diagnostic): surface tic density is gameable
-- a hollow pastiche outscores real 1960s paragraphs.  What a human reader actually
feels as "old-paper texture" is that the paragraph *does work*: it commits to
checkable specifics, it records what was expected against what happened, and it
carries the author's stance (surprise, failure, preference).

Three measures:
  claim   - falsifiable assertions: a number+unit, a figure/table ref, a strain or
            clone designation, a named vendor/model, a named person, "n of m".
            Fake prose cannot manufacture these without inventing data.
  expect  - expectation-vs-outcome contrast: what was supposed, what happened instead.
  decor   - decorative trailing clauses (", ...ing ...", ", which ...") that add no
            number, name or negation: they inflate without restricting.
"""
from __future__ import annotations

import re

WORD = re.compile(r"[A-Za-z][A-Za-z'\-]*")

CLAIM_PATTERNS = [
    r"\b\d+(?:\.\d+)?\s?(?:%|per cent|per ml|ml|mg|g|mm|cm|sec|min|hr|hours|C\b|M\b|mM|uM|"
    r"ug|ng|kg|fold|units?|volumes?|dpm|cpm|mol)\b",
    r"\b(?:fig|figs|table|tables)\.?\s*[0-9]",
    r"\b(?:strain|serotype|phage|clone|mutant|isolate)\s+[A-Z0-9][A-Za-z0-9\-]{1,}",
    r"\b(?:T[0-9]|K-?12|W6|B/r|Hfr\s?[A-Z0-9]*)\b",
    r"\b(?:Sigma|Difco|Worthington|Beckman|Spinco|Boehringer|Calbiochem|"
    r"Nutritional Biochemicals|Fisher|Mann Research|Pentex|Armour)\b",
    r"\b(?:Dr|Professor|Prof|Miss|Mrs|Mr)\.?\s+[A-Z][a-z]+",
    r"\b\d+\s+(?:of|out of)\s+\d+\b",
    r"\b(?:E\.\s?coli|B\.\s?subtilis|S\.\s?aureus|S\.\s?cerevisiae|D\.\s?melanogaster)\b",
]

EXPECT_PATTERNS = [
    r"\bwas (?:at first |originally |initially )?(?:expected|supposed|assumed|thought)\b",
    r"\bhad been (?:expected|supposed|assumed)\b",
    r"\bwe (?:had )?(?:supposed|assumed|expected)\b",
    r"\bcontrary to\b", r"\bunexpectedly\b", r"\bto our surprise\b",
    r"\bwe were surprised\b", r"\bdid not expect\b",
    r"\bit (?:was|seemed) at first\b", r"\bat first\b",
    r"\binstead\b", r"\brather than\b",
    r"\bin contrast to (?:our|this|the)\b",
    r"\bthis (?:was|is) not the case\b",
    r"\bwe were (?:unable|not able)\b",
    r"\bfailed to\b", r"\bdid not\b(?! expect)",
]

DECOR = re.compile(r",\s+(?:thereby\s+|thus\s+|which\s+)?([a-z]+ing|which|whose)\b([^.;]{0,90})", re.I)
SUMMARY_START = re.compile(
    r"^(?:thus|therefore|hence|in conclusion|in summary|taken together|overall|"
    r"these (?:results|findings|data)|this (?:study|work)|our (?:results|findings))", re.I)


def _sentences(text: str) -> list[str]:
    t = re.sub(r"\s+", " ", text).strip()
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+(?=[A-Z(\[])", t) if s.strip()]


def opening(text: str) -> dict:
    """Is the opening anchored in a concrete particular, rather than in a claim?

    Deliberately strict: a bare number or a capitalised word is not enough.  We ask
    for a quantity with units, a year, or an explicitly observational verb -- the
    markers that actually make a sentence read as "here is something I saw".
    """
    sents = _sentences(text)
    first = sents[0] if sents else ""
    words = WORD.findall(first)
    has_quantity = bool(re.search(
        r"\b\d+(?:\.\d+)?\s?(?:%|per cent|ml|mg|g|mm|cm|sec|min|hr|C\b|M\b|mM|uM|"
        r"ug|ng|kg|fold|units?|copies|log10)\b", first))
    has_year = bool(re.search(r"\b(?:18|19|20)\d\d\b", first))
    observational = bool(re.search(
        r"\b(?:observed|noticed|encountered|struck|surprised|unexpected|"
        r"could not be (?:told|distinguished|detected)|at (?:three|four|five|six|seven|"
        r"eight|nine|ten|\d+) (?:weeks|days|hours|months)|on examination|"
        r"when .* was (?:examined|tested)|in \d{4})\b", first, re.I))
    return {"first_sentence": first,
            "concrete": bool(has_quantity or has_year or observational),
            "words": len(words)}


def analyse(text: str) -> dict:
    words = len(WORD.findall(text))
    low = text.lower()
    sents = _sentences(text)

    claims = 0
    for p in CLAIM_PATTERNS:
        claims += len(re.findall(p, text, re.I))

    expect = sum(len(re.findall(p, low)) for p in EXPECT_PATTERNS)

    decor = 0
    for m in DECOR.finditer(text):
        tail = m.group(2) or ""
        if re.search(r"\d", tail) or re.search(r"\b[A-Z][a-z]{2,}\b", tail) or "not" in tail:
            continue                      # restricting clause, not decoration
        decor += 1

    last = sents[-1] if sents else ""
    summary_end = bool(SUMMARY_START.match(last.strip()))

    per100 = lambda n: round(100.0 * n / max(1, words), 2)  # noqa: E731
    return {
        "words": words,
        "claims": claims,
        "claim_per_100w": per100(claims),
        "expect": expect,
        "expect_per_100w": per100(expect),
        "decor": decor,
        "decor_per_100w": per100(decor),
        "summary_end": summary_end,
        "sentences": len(sents),
    }

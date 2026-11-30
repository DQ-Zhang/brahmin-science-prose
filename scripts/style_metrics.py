"""Style metrics shared by calibration and the checker.

Rates are per 1000 words unless the name says otherwise, so texts of different
length are comparable.  Names are stable: rubric.json keys must match.
"""
from __future__ import annotations

import re

import lexicons as LX

WORD = re.compile(r"[A-Za-z][A-Za-z'\-]*")

# The closing formula is only a tell when it closes a *summary of the whole paper*:
# a bare "In conclusion" was period-plausible inside a review, but
# "In conclusion, this study provides…" was not.
CLOSER_RX = (
    r"(?:in conclusion|in summary|taken together|to sum up|overall)\W+"
    r"(?:\w+\W+){0,10}?"
    r"(?:this study|this paper|this work|our (?:results|findings|work|data|understanding)|"
    r"these (?:results|findings|data))"
)


def sentences(text: str) -> list[str]:
    t = re.sub(r"\s*\n\s*", " ", text)
    t = re.sub(r"\s+", " ", t)
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z(\[])", t)
    return [p.strip() for p in parts if p.strip()]


def _count(text: str, phrases: list[str]) -> int:
    low = text.lower()
    return sum(len(re.findall(r"\b" + re.escape(p), low)) for p in phrases)


def _rate(n: float, words: int) -> float:
    return round(1000.0 * n / max(1, words), 4)


def compute(text: str) -> dict:
    tokens = WORD.findall(text)
    n_words = len(tokens)
    sents = sentences(text)
    lens = [len(WORD.findall(s)) for s in sents]
    lens = [x for x in lens if x >= 3]
    n_sent = max(1, len(lens))
    sl = sorted(lens)
    pick = lambda p: sl[min(len(sl) - 1, int(p * (len(sl) - 1)))] if sl else 0  # noqa: E731
    mean_len = sum(lens) / n_sent if lens else 0.0
    var = sum((x - mean_len) ** 2 for x in lens) / n_sent if lens else 0.0
    low = text.lower()

    semi_sents = sum(1 for s in sents if ";" in s)
    tail = text[-max(400, len(text) // 10):]

    we = len(re.findall(r"\bwe\b", low))
    our = len(re.findall(r"\bour\b", low))
    passive = len(re.findall(
        r"\b(?:is|are|was|were|be|been|being)\s+(?:\w+ly\s+)?\w+(?:ed|en|wn|t)\b", low))
    # OCR text is hard-wrapped, so normalise whitespace first or sentence-initial
    # connectives at the head of a line are missed.
    flat = re.sub(r"\s+", " ", low)
    # AI-leaning openers (scored, direction=low)
    init_conn = len(re.findall(
        r"(?:^|[.!?]\s)(?:furthermore|moreover|importantly|notably|overall|"
        r"additionally|in conclusion|taken together)\b", flat))
    # period-normal openers (reported only -- however/therefore are 1960s workhorses)
    init_conn_period = len(re.findall(
        r"(?:^|[.!?]\s)(?:however|thus|hence|therefore|accordingly|nevertheless)\b",
        flat))

    masked = mask_code(text)
    ai_strict = _count(masked, LX.AI_STRICT)
    ai_soft = _count(text, LX.AI_SOFT)
    ai_phrases = _count(masked, LX.AI_PHRASES)
    ai_subjects = sum(len(re.findall(p, mask_code(text).lower())) for p in LX.AI_SUBJECTS)
    closers_end = len(re.findall(CLOSER_RX, tail, re.I))
    hedges = _count(masked, LX.HEDGE_STACKS)
    ai_patterns, _pattern_hits = count_patterns(masked)
    ai_openers = sum(1 for _ in re.finditer(LX.AI_OPENERS, masked))

    bullets = len(re.findall(LX.BULLET_BLOCK, text))
    bolds = len(re.findall(LX.BOLD, text))
    headings = len(re.findall(LX.HEADING, text))
    persons = len(re.findall(LX.PERSON_TITLES, text))
    numbers = len(re.findall(r"\b\d+(?:\.\d+)?\s?(?:%|ml|mg|g|mm|cm|sec|min|hr|C|M|mM|"
                             r"μ|ug|ng|kg|per cent|units?)\b", text, re.I))

    return {
        "words": n_words,
        "sentences": len(sents),
        "mean_sent_len": round(mean_len, 2),
        "median_sent_len": pick(0.5),
        "p90_sent_len": pick(0.9),
        "sd_sent_len": round(var ** 0.5, 2),
        "cv_sent_len": round((var ** 0.5) / mean_len, 3) if mean_len else 0.0,
        "share_sent_gt30": round(sum(1 for x in lens if x > 30) / n_sent, 3),
        "share_sent_gt40": round(sum(1 for x in lens if x > 40) / n_sent, 3),
        "semicolon_sentence_share": round(semi_sents / n_sent, 4),
        "semicolon_per_1k": _rate(text.count(";"), n_words),
        "colon_per_1k": _rate(text.count(":"), n_words),
        "emdash_per_1k": _rate(text.count("\u2014"), n_words),
        "we_per_1k": _rate(we, n_words),
        "our_per_1k": _rate(our, n_words),
        "passive_per_1k": _rate(passive, n_words),
        "init_connective_per_1k": _rate(init_conn, n_words),
        "init_connective_period_per_1k": _rate(init_conn_period, n_words),
        "archaic_per_1k": _rate(_count(text, LX.PERIOD_ARCHAIC), n_words),
        "litotes_per_1k": _rate(_count(text, LX.PERIOD_LITOTES), n_words),
        "tentative_per_1k": _rate(_count(text, LX.PERIOD_TENTATIVE), n_words),
        "ack_per_1k": _rate(_count(text, LX.PERIOD_ACK), n_words),
        "attribution_per_1k": _rate(_count(text, LX.PERIOD_ATTRIBUTION), n_words),
        "epistemic_per_1k": _rate(_count(text, LX.PERIOD_EPISTEMIC), n_words),
        "concrete_per_1k": _rate(_count(text, LX.PERIOD_CONCRETE), n_words),
        "latin_rhetorical_per_1k": _rate(_count(text, LX.PERIOD_LATIN_RHETORICAL), n_words),
        "person_titles": persons,
        "numbers_with_units_per_1k": _rate(numbers, n_words),
        "ai_strict_per_1k": _rate(ai_strict + ai_phrases, n_words),
        "ai_soft_per_1k": _rate(ai_soft, n_words),
        "ai_subjects_per_1k": _rate(ai_subjects, n_words),
        "ai_closers_end": closers_end,
        "hedge_stacks_per_1k": _rate(hedges, n_words),
        "ai_patterns_per_1k": _rate(ai_patterns, n_words),
        "ai_patterns": ai_patterns,
        "ai_openers_per_1k": _rate(ai_openers, n_words),
        "bullets": bullets,
        "bolds": bolds,
        "headings": headings,
    }


def mask_code(text: str) -> str:
    """Replace inline code and fenced blocks with spaces of equal length.

    Offsets survive, so a quoted bad example ("`delve`") is not counted as a use
    of the word, while reported spans still point into the original text."""
    import re as _re
    text = _re.sub(r"(?ms)^```.*?^```", lambda m: " " * len(m.group(0)), text)
    return _re.sub(r"`[^`\n]*`", lambda m: " " * len(m.group(0)), text)


def count_patterns(text: str) -> tuple[int, list[tuple[str, str]]]:
    """Count hard sentence-shape tells; return (hard_total, all hits).

    Candidate patterns (tricolon, rhetorical question) are returned among the hits
    but excluded from the total, because they occur in authentic period prose.
    """
    low = text.lower()
    hits: list[tuple[str, str]] = []
    hard = 0
    for key, rx, _note in LX.AI_PATTERNS:
        for m in re.finditer(rx, low):
            hits.append((key, m.group(0)))
            if key not in LX.AI_PATTERN_CANDIDATES:
                hard += 1
    return hard, hits[:80]


def find_offenders(text: str) -> dict:
    """Concrete spans to show the author, not just counts."""
    masked = mask_code(text)
    low = masked.lower()
    out = {"ai_words": [], "ai_phrases": [], "ai_subjects": [], "closers": [],
           "emdash_context": [], "hedges": [], "ai_patterns": []}
    for w in LX.AI_STRICT + LX.AI_SOFT:
        m = re.search(r"\b" + re.escape(w), low)
        if m:
            out["ai_words"].append((w, text[max(0, m.start() - 40):m.end() + 40].replace("\n", " ")))
    for p in LX.AI_PHRASES:
        i = low.find(p)
        if i >= 0:
            out["ai_phrases"].append((p, text[max(0, i - 40):i + len(p) + 40].replace("\n", " ")))
    for pat in LX.AI_SUBJECTS:
        m = re.search(pat, low)
        if m:
            out["ai_subjects"].append((m.group(0), text[max(0, m.start() - 40):m.end() + 60].replace("\n", " ")))
    tail_start = max(0, len(text) - max(400, len(text) // 10))
    for p in LX.AI_CLOSERS:
        i = low.find(p, tail_start)
        if i >= 0:
            out["closers"].append((p, text[max(0, i - 50):i + len(p) + 50].replace("\n", " ")))
    for m in list(re.finditer(r"\u2014", text))[:5]:
        out["emdash_context"].append(text[max(0, m.start() - 40):m.end() + 40].replace("\n", " "))
    for p in LX.HEDGE_STACKS:
        i = low.find(p)
        if i >= 0:
            out["hedges"].append((p, text[max(0, i - 40):i + len(p) + 40].replace("\n", " ")))
    for key, rx, note in LX.AI_PATTERNS:
        for m in list(re.finditer(rx, low))[:3]:
            out["ai_patterns"].append((key, text[max(0, m.start() - 40):m.end() + 40].replace("\n", " "), note))
    return out


# --------------------------------------------------------------- scoring
# direction: high = period prose scores high on it; low = the modern habit runs high.
# norm: "p25" = normalise between the corpus p25 and p75; "zero" = from 0 to p75
#       (sparse devices are absent in many individual papers, so the floor is 0).
PERIOD_SPEC = {
    "semicolon_sentence_share": ("high", 3.0, "p25"),
    "share_sent_gt30": ("high", 1.5, "p25"),
    "cv_sent_len": ("high", 2.5, "p25"),
    "median_sent_len": ("high", 0.5, "p25"),
    "passive_per_1k": ("high", 2.0, "p25"),
    "we_per_1k": ("band", 2.0, "p25"),
    "archaic_per_1k": ("high", 1.5, "zero"),
    "litotes_per_1k": ("high", 2.0, "zero"),
    "tentative_per_1k": ("high", 2.0, "p25"),
    "attribution_per_1k": ("high", 2.0, "zero"),
    "ack_per_1k": ("high", 1.0, "zero"),
    "latin_rhetorical_per_1k": ("high", 0.5, "zero"),
    "person_titles": ("high", 1.0, "zero"),
    "concrete_per_1k": ("high", 2.0, "p25"),
    "numbers_with_units_per_1k": ("high", 2.0, "p25"),
    "init_connective_per_1k": ("low", 2.0, "p25"),
    "emdash_per_1k": ("low", 2.0, "zero"),
}


def clip(x, lo=0.0, hi=1.0):
    return max(lo, min(hi, x))


def period_raw(m, metrics):
    """Weighted mean of per-metric positions in [0,1]; comparable across texts."""
    num = den = 0.0
    for name, (direction, weight, norm) in PERIOD_SPEC.items():
        spec = metrics[name]
        x = float(m.get(name, 0.0))
        p25, p75 = float(spec["p25"]), float(spec["p75"])
        if direction == "band":
            # period papers sit inside a band; both tails are off-register.
            # p05/p95 rather than p25/p75, because a 300-word excerpt inflates
            # the rate of any rare construction.
            lo_b, hi_b = float(spec.get("p05", p25)), float(spec.get("p95", p75))
            med = (lo_b + hi_b) / 2.0
            half = max(1e-6, (hi_b - lo_b) / 2.0)
            pos = clip(1.0 - abs(x - med) / half)
        else:
            lo = 0.0 if norm == "zero" else p25
            hi = p75 if p75 > (lo + 1e-6) else lo + 1e-6
            pos = clip((x - lo) / (hi - lo))
            if direction == "low":
                pos = 1.0 - pos
        num += weight * pos
        den += weight
    return num / max(1e-9, den)


def percentile_of(raw, table):
    """Map a raw score onto 0-100 using stored [value, percentile] knots."""
    knots = sorted((v, p) for v, p in table)
    if raw <= knots[0][0]:
        return round(100.0 * knots[0][1], 1)
    if raw >= knots[-1][0]:
        return round(100.0 * knots[-1][1], 1)
    for (v0, p0), (v1, p1) in zip(knots, knots[1:]):
        if v0 <= raw <= v1:
            t = (raw - v0) / max(1e-9, (v1 - v0))
            return round(100.0 * (p0 + t * (p1 - p0)), 1)
    return 50.0


def ai_severity(m):
    """Absolute 0-100 AI-flavour severity with named components."""
    parts = {
        "banned words/collocations": min(100.0, 55.0 * m["ai_strict_per_1k"] + 8.0 * m["ai_soft_per_1k"]),
        "sentence shapes (not X but Y, ...)": min(100.0, 45.0 * m["ai_patterns_per_1k"]),
        "study/results as the subject of a judgement": min(100.0, 55.0 * m["ai_subjects_per_1k"]),
        "summary ending": min(100.0, 30.0 * m["ai_closers_end"]),
        "em dashes": min(100.0, 30.0 * m["emdash_per_1k"]),
        "bullets/bold/headings": min(100.0, 15.0 * (m["bullets"] + m["bolds"] + m["headings"])),
        "stacked hedges": min(100.0, 50.0 * m["hedge_stacks_per_1k"]),
    }
    vals = sorted(parts.values(), reverse=True)
    score = vals[0] if vals else 0.0
    if len(vals) > 1:
        score = min(100.0, score + 0.2 * vals[1])
    reasons = [f"{k} ({v:.0f})" for k, v in parts.items() if v >= 15]
    return round(score, 1), reasons

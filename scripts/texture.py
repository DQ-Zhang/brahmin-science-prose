"""Texture tests: continuous stream / shifting views / unsettled close.

These are the three properties the author asked for, turned into things a program
can partially see.  Each returns measurable evidence plus a verdict; none of them
is a style score -- they answer "is this texture present in this text?".

Calibrated on 200 papers of the 1960-79 corpus; thresholds live in THRESHOLDS.
"""
from __future__ import annotations

import re

WORD = re.compile(r"[A-Za-z][A-Za-z'\-]*")

ABSTRACT_SUBJECT = re.compile(
    r"^(?:The|These|This|Such|Our|Their)\s+"
    r"(?:results?|findings?|data|studies|study|analysis|observations?|evidence|"
    r"investigation|work|approach|method|experiments?|measurements?|"
    r"phenomenon|mechanism|process|effect|role|importance|significance)\b", re.I)

FILLER_OPENER = re.compile(
    r"^(?:It is (?:worth|important|interesting) (?:noting|to note)|"
    r"It should be (?:noted|borne in mind)|It was (?:found|observed|noted) that|"
    r"It is (?:clear|evident) that)\b", re.I)

CONNECTIVE_ONLY = re.compile(r"^(?:Moreover|Furthermore|Additionally|In addition)\b", re.I)

# a turn that is driven by evidence, not by rhetoric
DEVIATION = re.compile(
    r"\b(?:however|by contrast|in contrast|conversely|whereas|"
    r"not all|not every|only when|only after|only in|in rare cases|unexpectedly|"
    r"contrary to|surprisingly|rather than)\b", re.I)
EVIDENCE = re.compile(r"\b\d")
SIGNPOST = re.compile(
    r"^(?:To (?:test|examine|determine|ask|see)|We (?:next|then|further)|"
    r"Next,|To this end|In order to)\b", re.I)

LIMITATION = re.compile(
    r"\b(?:limitation|cannot (?:exclude|rule out|decide|distinguish)|"
    r"we have not been able|remains? (?:unclear|obscure|to be|undetermined)|"
    r"it is not (?:known|clear)|beyond the (?:scope|capacity)|"
    r"our (?:estimate|data|sample) (?:cannot|do not))\b", re.I)
SUMMARY = re.compile(
    r"\b(?:in conclusion|in summary|taken together|overall|in closing|"
    r"to sum up|this study (?:provides|offers|sheds))\b", re.I)


def _sentences(text: str) -> list[str]:
    t = re.sub(r"\s+", " ", text).strip()
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+(?=[A-Z(\[])", t) if s.strip()]


def _paragraphs(text: str) -> list[str]:
    ps = [re.sub(r"\s+", " ", p).strip() for p in re.split(r"\n\s*\n", text)]
    return [p for p in ps if len(WORD.findall(p)) >= 25]


def per_1k(n: float, words: int) -> float:
    return round(1000.0 * n / max(1, words), 2)


def analyse(text: str) -> dict:
    words = len(WORD.findall(text))
    sents = _sentences(text)
    paras = _paragraphs(text)
    n_sent = max(1, len(sents))

    abstract = sum(1 for s in sents if ABSTRACT_SUBJECT.match(s))
    filler = sum(1 for s in sents if FILLER_OPENER.match(s))
    conn = sum(1 for p in paras if CONNECTIVE_ONLY.match(p))

    # shifting views: a turn counts only when deviation and a number/condition
    # appear in the same sentence -- rhetoric alone does not count.
    turns = 0
    turn_sents = []
    for i, s in enumerate(sents):
        if DEVIATION.search(s) and EVIDENCE.search(s):
            turns += 1
            nxt = sents[i + 1] if i + 1 < len(sents) else ""
            turn_sents.append({"sentence": s[:220], "signposted": bool(SIGNPOST.match(nxt))})
    signposted = sum(1 for t in turn_sents if t["signposted"])

    # unsettled close: last paragraph
    last = paras[-1] if paras else ""
    has_lim = bool(LIMITATION.search(last))
    has_sum = bool(SUMMARY.search(last))
    last_sent = _sentences(last)[-1] if last else ""
    lens = [len(WORD.findall(s)) for s in sents if len(WORD.findall(s)) >= 3]
    mean_len = sum(lens) / max(1, len(lens))
    last_short = len(WORD.findall(last_sent)) < mean_len

    return {
        "words": words,
        "sentences": len(sents),
        "paragraphs": len(paras),
        "abstract_subject_ratio": round(abstract / n_sent, 3),
        "filler_opener_per_1k": per_1k(filler, words),
        "connective_para_starts": conn,
        "connective_para_start_ratio": round(conn / max(1, len(paras)), 3),
        "turns": turns,
        "turns_per_1k": per_1k(turns, words),
        "turn_signpost_ratio": round(signposted / max(1, turns), 2),
        "close_has_limitation": has_lim,
        "close_has_summary": has_sum,
        "close_last_sentence_short": last_short,
        "close_last_sentence_words": len(WORD.findall(last_sent)),
        "mean_sentence_words": round(mean_len, 1),
        "turn_examples": turn_sents[:4],
    }


def report_card(m: dict) -> list[dict]:
    """Per-item texture report.  These are TARGETS, not gates.

    The 1960-79 corpus itself meets only some of them (noted as `corpus`), because
    the aim is to go past the average classic paper, not to reproduce it.
    """
    t = THRESHOLDS
    items = [
        # --- continuous stream -------------------------------------------------
        {"texture": "stream", "item": "abstract subjects per sentence",
         "value": m["abstract_subject_ratio"], "target": f"<= {t['abstract_subject_max']:.2f}",
         "corpus": "p50 0.02, p90 0.05",
         "ok": m["abstract_subject_ratio"] <= t["abstract_subject_max"]},
        {"texture": "stream", "item": "filler openers (It is worth noting...)",
         "value": f"{m['filler_opener_per_1k']}/1000w",
         "target": f"<= {t['filler_per_1k_max']}/1000w",
         "corpus": "p90 0.28/1000w",
         "ok": m["filler_opener_per_1k"] <= t["filler_per_1k_max"]},
        {"texture": "stream", "item": "paragraphs opening on a bare connective",
         "value": m["connective_para_starts"],
         "target": f"<= {t['connective_ratio_max']:.0%} of paragraphs",
         "corpus": "p90: none",
         "ok": m["connective_para_start_ratio"] <= t["connective_ratio_max"]},
        # --- shifting views ----------------------------------------------------
        {"texture": "views", "item": "evidence-driven turns",
         "value": f"{m['turns']} ({m['turns_per_1k']}/1000w)",
         "target": f">= {t['turns_min_per_1k']}/1000w",
         "corpus": "p50 0.92/1000w",
         "ok": m["turns_per_1k"] >= t["turns_min_per_1k"]},
        {"texture": "views", "item": "turns followed by a signpost",
         "value": f"{m['turn_signpost_ratio']:.0%}" if m["turns"] else "n/a",
         "target": f">= {t['signpost_min']:.0%}",
         "corpus": "rare (target, not norm)",
         "ok": m["turns"] == 0 or m["turn_signpost_ratio"] >= t["signpost_min"]},
        # --- unsettled close ----------------------------------------------------
        {"texture": "close", "item": "closing paragraph states a limit",
         "value": "yes" if m["close_has_limitation"] else "no",
         "target": "yes", "corpus": "10% of papers",
         "ok": m["close_has_limitation"]},
        {"texture": "close", "item": "closing paragraph uses a summary formula",
         "value": "yes" if m["close_has_summary"] else "no",
         "target": "no", "corpus": "5% of papers; 70% of AI samples",
         "ok": not m["close_has_summary"]},
        {"texture": "close", "item": "final sentence shorter than the mean",
         "value": f"{m['close_last_sentence_words']}w vs {m['mean_sentence_words']}w mean",
         "target": "yes", "corpus": "74% of papers",
         "ok": m["close_last_sentence_short"]},
    ]
    return items


# Calibrated on 200 corpus papers; see scripts/calibrate_texture.py
THRESHOLDS = {
    "abstract_subject_max": 0.05,
    "filler_per_1k_max": 0.30,
    "connective_ratio_max": 0.10,
    "turns_min_per_1k": 0.50,
    "signpost_min": 0.20,
}

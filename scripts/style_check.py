"""style_check - score a text against the 1960-79 register and flag AI tells.

  python tools/style_check.py draft.md
  python tools/style_check.py draft.md --json
  python tools/style_check.py papers/ --batch

Score semantics:
  period_score  0-100, percentile within the 1960-79 corpus
                (50 = the median paper of the corpus, 75 = upper quartile)
  ai_score      0-100 absolute severity of current-LLM tells (0 = clean)

Exit code is 0 even for a poor score: the score is information, not a failure.
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True      # keep the skill directory clean of __pycache__
import para_metrics as PM  # noqa: E402
import style_metrics as M  # noqa: E402
import texture as TX  # noqa: E402
import lexicons as LX  # noqa: E402

# --- paragraph gate thresholds, calibrated on 230 real 1960s paragraphs ------
# real: claims/100w p50=1.35 (AI p50=0.00, 95% of AI paragraphs have none)
#       decor/100w p50=0.00 p90=0.60 (AI p50=1.09)
#       summary-ending paragraphs 2.6% (AI 35%)
#       tics/1k p50=0 p90=8.8 p95=10.4 (pastiche written to hit tics: 25)
#       we/1k p95=8.7
CLAIM100_MIN = 0.5
DECOR100_MAX = 0.6
SUMMARY_MAX_SHARE = 0.10
TIC1K_MAX = 10.0
WE1K_MAX = 9.0

try:                                    # Chinese output on Windows consoles
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:                       # noqa: BLE001
    pass

RUBRIC = os.path.join(HERE, "rubric.json")


def load_rubric(path: str) -> dict:
    if not os.path.exists(path):
        sys.exit(f"rubric not found: {path}\nrun: python scripts/calibrate.py")
    return json.load(open(path, encoding="utf-8"))


def explain_rows(m: dict, r: dict) -> list[dict]:
    rows = []
    for name, (direction, weight, norm) in M.PERIOD_SPEC.items():
        x = float(m.get(name, 0.0))
        lo = 0.0 if norm == "zero" else float(r["metrics"][name]["p25"])
        hi = float(r["metrics"][name]["p75"])
        pos = M.clip((x - lo) / max(1e-9, hi - lo))
        if direction == "low":
            pos = 1.0 - pos
        verdict = ("low" if pos < 0.34 else
                   "high" if (pos > 0.9 and direction == "low") else "ok")
        rows.append({"metric": name, "value": round(x, 3), "lo": lo, "hi": hi,
                     "direction": direction, "position": round(pos, 3), "verdict": verdict})
    return rows


def analyse(text: str, rubric: dict) -> dict:
    m = M.compute(text)
    raw = M.period_raw(m, rubric["metrics"])
    pscore = M.percentile_of(raw, rubric["period_scale"])
    ascore, areasons = M.ai_severity(m)
    if ascore >= 55:
        averdict = "clear AI flavour"
    elif ascore >= 25:
        averdict = "traces of AI flavour"
    else:
        averdict = "no significant AI flavour"
    if pscore < 25:
        eran = "contemporary academic register"
    elif pscore < 50:
        eran = "leaning modern"
    elif pscore < 75:
        eran = "close to the 1960-79 corpus"
    else:
        eran = "upper quartile of the corpus"
    return {"metrics": m, "period_raw": round(raw, 4), "period_score": pscore,
            "ai_score": ascore, "ai_verdict": averdict, "register": eran,
            "rows": explain_rows(m, rubric),
            "ai_reasons": areasons, "offenders": M.find_offenders(text)}


def report(path: str, rubric: dict, as_json: bool = False, emit: bool = True) -> dict:
    text = open(path, encoding="utf-8").read()
    out = analyse(text, rubric)
    m = out["metrics"]
    out["file"] = path
    out["words"] = m["words"]
    if as_json:
        if emit:
            print(json.dumps(out, ensure_ascii=False, indent=1))
        return out
    if not emit:
        return out

    print(f"\n=== {os.path.basename(path)}  ({m['words']} words) ===")
    print(f"period register {out['period_score']:5.1f}/100 -- {out['register']}"
          f"  (50 = median of the 1960-79 corpus)")
    print(f"AI flavour      {out['ai_score']:5.1f}/100 -- {out['ai_verdict']}")
    print("  (statistical proxies only -- the judgment is a reading, not a number)")

    if out["ai_reasons"]:
        print("  drivers: " + "; ".join(out["ai_reasons"]))
    print("\nKey metrics ([lo, hi] = corpus p25-p75; 'low' = further from the period):")
    for row in out["rows"]:
        mark = {"low": "<", "high": "^", "ok": " "}[row["verdict"]]
        print(f"  {row['metric']:30s} {row['value']:>8}  [{row['lo']}, {row['hi']}] {mark}")
    off = out["offenders"]
    hits = off["ai_words"] + off["ai_phrases"] + off["ai_subjects"] + off["closers"] + off["hedges"]
    if hits:
        print("\nSpans to fix:")
        for name, ctx in hits[:10]:
            print(f"  · {name} :: …{ctx[:120]}…")
    if off["emdash_context"]:
        print("\nEm dashes (2 occurrences in 5.37M words of the corpus):")
        for ctx in off["emdash_context"][:3]:
            print(f"  · …{ctx[:120]}…")
    return out


def split_paragraphs(text: str) -> list[str]:
    blocks = [re.sub(r"\s+", " ", b.strip()) for b in re.split(r"\n\s*\n", text) if b.strip()]
    if len(blocks) == 1 and len(blocks[0].split()) > 320:
        sents = re.split(r"(?<=[.!?])\s+(?=[A-Z(\[])", blocks[0])
        out, cur = [], []
        for s in sents:
            cur.append(s)
            if len(cur) >= 5:
                out.append(" ".join(cur))
                cur = []
        if cur:
            out.append(" ".join(cur))
        blocks = out
    return blocks


def paragraph_gate(p_text: str) -> dict:
    a = PM.analyse(p_text)
    m = M.compute(p_text)
    tics = (m["archaic_per_1k"] + m["litotes_per_1k"] + m["ack_per_1k"]
            + m["attribution_per_1k"] + m["tentative_per_1k"])
    flags = []
    if a["claims"] == 0:
        flags.append("no checkable claim")
    if a["decor_per_100w"] > DECOR100_MAX:
        flags.append(f"{a['decor']} decorative trailing clause(s)")
    if a["summary_end"]:
        flags.append("summary-formula ending")
    if tics > TIC1K_MAX:
        flags.append(f"period tics {tics:.1f}/1000w")
    if m["we_per_1k"] > WE1K_MAX:
        flags.append(f"we {m['we_per_1k']:.1f}/1000w")
    return {"words": a["words"], "claims": a["claims"],
            "claim100": round(a["claim_per_100w"], 2),
            "decor": a["decor"], "decor100": round(a["decor_per_100w"], 2),
            "summary_end": a["summary_end"], "tics": round(tics, 2),
            "we": round(m["we_per_1k"], 2), "flags": flags, "clean": not flags}


def report_paragraphs(path: str, as_json: bool = False, emit: bool = True) -> dict:
    """Paragraph gate: does the text do work?  Aggregates at document level and
    names the offending paragraphs.  Deliberately not a 0-100 'flavour score'."""
    text = open(path, encoding="utf-8").read()
    paras = [p for p in split_paragraphs(text) if len(p.split()) >= 40]
    rows = [paragraph_gate(p) for p in paras]
    n = len(rows)
    words = sum(r["words"] for r in rows) or 1
    claims = sum(r["claims"] for r in rows)
    claim100 = round(100.0 * claims / words, 2)
    decor100 = round(sum(r["decor"] for r in rows) * 100.0 / words, 2)
    tics = round(sum(r["tics"] * r["words"] for r in rows) / words, 2) if rows else 0.0
    we = round(sum(r["we"] * r["words"] for r in rows) / words, 2) if rows else 0.0
    summary_share = round(sum(1 for r in rows if r["summary_end"]) / max(1, n), 2)

    fails = []
    if claim100 < CLAIM100_MIN:
        fails.append(f"checkable claims {claim100}/100 words < {CLAIM100_MIN} (real paragraphs median 1.35; AI 0.00)")
    if decor100 > DECOR100_MAX:
        fails.append(f"decorative trailing clauses {decor100}/100 words > {DECOR100_MAX} (real p90 0.60; AI 1.09)")
    if summary_share > SUMMARY_MAX_SHARE:
        fails.append(f"summary-formula endings {100*summary_share:.0f}% > {100*SUMMARY_MAX_SHARE:.0f}% (real 2.6%; AI 35%)")

    pastiche = (tics > TIC1K_MAX and claim100 < CLAIM100_MIN)

    # Rates are unstable on short texts: 2 occurrences in 146 words reads as
    # 13.7/1k.  Judge counts with a length-aware floor instead.
    we_count = len(re.findall(r"\bwe\b", text, re.I))
    tic_count = round(tics * words / 1000.0)
    we_budget = max(2, round(words * WE1K_MAX / 1000.0))
    tic_budget = max(3, round(words * TIC1K_MAX / 1000.0))
    if we_count > we_budget:
        fails.append(f"we {we_count} occurrences > budget {we_budget} ({we}/1000w; real p95 8.7)")
    if tic_count > tic_budget:
        fails.append(f"period tics {tic_count} occurrences > budget {tic_budget} ({tics}/1000w; real p95 10.4)")

    open_flags = [PM.opening(p)["concrete"] for p in paras]
    open_share = round(100 * sum(open_flags) / max(1, len(open_flags)))

    out = {"file": path, "paragraphs": n, "claims": claims, "claim100": claim100,
           "decor100": decor100, "tics": tics, "we": we,
           "summary_share": summary_share, "pass": not fails, "fails": fails,
           "pastiche_flag": pastiche, "observation_open_share": open_share,
           "flagged": [{"index": i + 1, **r} for i, r in enumerate(rows) if r["flags"]]}

    if as_json:
        if emit:
            print(json.dumps(out, ensure_ascii=False, indent=1))
        return out
    if not emit:
        return out

    verdict = "PASS" if not fails else "FAIL"
    print(f"\n=== {os.path.basename(path)}  paragraph gate: {verdict}  "
          f"({n} paragraphs / {words} words) ===")
    print("  TRIAGE ONLY: regex proxies from pre-LLM stylometry. They can raise a\n"
          "  suspicion, never settle one. Read the text yourself, and let an\n"
          "  independent reviewer judge.")

    print(f"  claims {claim100}/100w   decoration {decor100}/100w   "
          f"tics {tics}/1000w   we {we}/1000w   summary-endings {100*summary_share:.0f}%")
    for f in fails:
        print(f"  ✗ {f}")
    if out["flagged"]:
        print("  Paragraphs to fix:")
        for r in out["flagged"][:6]:
            print(f"    #{r['index']} ({r['words']}w) " + "; ".join(r["flags"]))
    op = PM.opening(text)
    print(f"  opening ({'concrete anchor' if op['concrete'] else 'abstract -- the contract asks for an observation or anomaly to open on'}): "
          f"{op['first_sentence'][:90]}")
    print(f"  observation openings: {open_share}% of paragraphs "
          f"(target 25-40%; the paper's FIRST paragraph should have one)")
    if pastiche:
        print("\n  WARNING: pastiche -- dense period tics, few claims. Text shaped like the metric.")
        print("    Fix: delete tics, add facts (numbers, strains, vendors, named people). Do not add rhetoric.")
    print("\n  Note: the gate judges whether the text does work, not whether it is well written."
          "Do not pad to pass -- padding is exactly what it detects.")
    return out


def report_texture(path: str, as_json: bool = False, emit: bool = True) -> dict:
    """Texture report card: continuous stream / shifting views / unsettled close.

    These are TARGETS (the aim is to go past the average classic paper), so the
    card reports presence per item rather than passing or failing the text."""
    text = open(path, encoding="utf-8").read()
    m = TX.analyse(text)
    card = TX.report_card(m)
    out = {"file": path, "words": m["words"], "card": card, "metrics": m}
    if as_json:
        if emit:
            print(json.dumps(out, ensure_ascii=False, indent=1))
        return out
    if not emit:
        return out

    print(f"\n=== {os.path.basename(path)}  texture card  ({m['words']} words, "
          f"{m['paragraphs']} paragraphs) ===")
    print("  TRIAGE ONLY: regex proxies from pre-LLM stylometry. They can raise a\n"
          "  suspicion, never settle one. Read the text yourself, and let an\n"
          "  independent reviewer judge.")

    titles = {"stream": "1. continuous stream (no re-reading)",
              "views": "2. shifting views (expectation / deviation / next step)",
              "close": "3. unsettled close (evidence closed, boundary open)"}
    for key in ("stream", "views", "close"):
        items = [c for c in card if c["texture"] == key]
        good = sum(1 for c in items if c["ok"])
        print(f"\n{titles[key]}   [{good}/{len(items)}]")
        for c in items:
            mark = "ok  " if c["ok"] else "MISS"
            print(f"  {mark} {c['item']}: {c['value']}  (target {c['target']}; "
                  f"corpus {c['corpus']})")
    turns = m["turn_examples"]
    if turns:
        print("\n  turns found:")
        for t in turns[:3]:
            print(f"    - {t['sentence'][:150]}"
                  f"{'' if t['signposted'] else '   [no signpost follows]'}")
    if m["paragraphs"] and m["words"] / m["paragraphs"] > 350:
        print("\n  NOTE: paragraph split looks unreliable (mean paragraph >350 words -- "
              "common in text extracted from PDFs). Treat per-item values as advisory.")
    print("\n  Targets, not gates: the 1960-79 corpus itself meets only some of them.")
    return out


def report_ai(path: str, as_json: bool = False, emit: bool = True) -> dict:
    """Every literal AI tell in the text, with spans and repairs.

    Literal matches only: a hit is a question to ask about that sentence, never a
    verdict.  The reviewer in references/reviewer.md is the judge."""
    text = open(path, encoding="utf-8").read()
    low = M.mask_code(text).lower()
    m = M.compute(text)
    off = M.find_offenders(text)
    rows = []
    for w in LX.AI_STRICT:
        for mm in list(re.finditer(r"\b" + re.escape(w), low))[:3]:
            rows.append({"class": "tier 1 word", "hit": w,
                         "quote": text[max(0, mm.start() - 50):mm.end() + 50].replace("\n", " "),
                         "fix": "period-legal alternative or delete"})
    for w in LX.AI_DENSITY:
        for mm in list(re.finditer(r"\b" + re.escape(w), low))[:3]:
            rows.append({"class": "tier 2 density", "hit": w,
                         "quote": text[max(0, mm.start() - 50):mm.end() + 50].replace("\n", " "),
                         "fix": "one per 1000 words at most; never twice in a paragraph"})
    for p in LX.AI_PHRASES:
        i = low.find(p)
        if i >= 0:
            rows.append({"class": "phrase", "hit": p,
                         "quote": text[max(0, i - 50):i + len(p) + 50].replace("\n", " "),
                         "fix": "see the replacement table in references/ai-tells.md"})
    for p in LX.AI_ACADEMIC:
        i = low.find(p)
        if i >= 0:
            rows.append({"class": "academic formula", "hit": p,
                         "quote": text[max(0, i - 50):i + len(p) + 50].replace("\n", " "),
                         "fix": "delete the frame; state the fact"})
    for key, quote, note in off.get("ai_patterns", []):
        tag = key + (" [candidate]" if key in LX.AI_PATTERN_CANDIDATES else "")
        rows.append({"class": "sentence shape", "hit": tag, "quote": quote, "fix": note})
    for mo in list(re.finditer(LX.AI_OPENERS, text))[:6]:
        rows.append({"class": "paragraph-opening connective", "hit": mo.group(1),
                     "quote": text[max(0, mo.start() - 30):mo.end() + 60].replace("\n", " "),
                     "fix": "advance the argument instead of signposting it"})
    sev, reasons = M.ai_severity(m)
    out = {"file": path, "words": m["words"], "ai_score": sev, "reasons": reasons,
           "patterns_per_1k": m["ai_patterns_per_1k"], "hits": rows}
    if as_json:
        if emit:
            print(json.dumps(out, ensure_ascii=False, indent=1))
        return out
    if not emit:
        return out
    print(f"\n=== {os.path.basename(path)}  AI tells  ({m['words']} words, "
          f"{len(rows)} literal hits, shapes {m['ai_patterns_per_1k']}/1000w) ===")
    print("  Literal matches only. Each is a question about that sentence, not a verdict.")
    order = ["sentence shape", "tier 1 word", "phrase", "academic formula",
             "paragraph-opening connective", "tier 2 density"]
    for cls in order:
        group = [r for r in rows if r["class"] == cls]
        if not group:
            continue
        print(f"\n  [{cls}]  {len(group)}")
        for r in group[:6]:
            print(f"    {r['hit']:<28s} | {r['quote'][:110]}")
            print(f"    {'':28s}   fix: {r['fix']}")
    if not rows:
        print("\n  No listed tells found. Absence proves nothing: read it.")
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("target")
    ap.add_argument("--rubric", default=RUBRIC)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--batch", action="store_true")
    ap.add_argument("--para", action="store_true",
                    help="paragraph gate: does each paragraph do work? (no style score)")
    ap.add_argument("--texture", action="store_true",
                    help="texture card: continuous stream / shifting views / unsettled close")
    ap.add_argument("--ai", action="store_true",
                    help="literal AI tells: banned words, phrases, sentence shapes, openers")
    args = ap.parse_args()

    if args.ai:
        files = ([p for p in glob.glob(os.path.join(args.target, "**", "*"), recursive=True)
                  if p.lower().endswith((".txt", ".md"))] if args.batch else [args.target])
        for f in files:
            report_ai(f, as_json=args.json)
        return 0

    if args.texture:
        files = ([p for p in glob.glob(os.path.join(args.target, "**", "*"), recursive=True)
                  if p.lower().endswith((".txt", ".md"))] if args.batch else [args.target])
        for f in files:
            report_texture(f, as_json=args.json)
        return 0

    rubric = load_rubric(args.rubric)
    if args.para:
        files = ([p for p in glob.glob(os.path.join(args.target, "**", "*"), recursive=True)
                  if p.lower().endswith((".txt", ".md"))] if args.batch else [args.target])
        for f in files:
            report_paragraphs(f, as_json=args.json)
        return 0
    if args.batch:
        files = [p for p in glob.glob(os.path.join(args.target, "**", "*"), recursive=True)
                 if p.lower().endswith((".txt", ".md"))]
    else:
        files = [args.target]
    if not files:
        print("no input files")
        return 1
    results = [report(f, rubric, as_json=args.json, emit=not args.batch) for f in files]
    if args.batch:
        print(f"{'file':56s} {'period':>7s} {'ai':>7s}  verdict")
        for r in sorted(results, key=lambda x: -x["ai_score"]):
            print(f"{os.path.basename(r['file'])[:56]:56s} {r['period_score']:7.1f} "
                  f"{r['ai_score']:7.1f}  {r['ai_verdict']}")
        ps = sorted(r["period_score"] for r in results)
        a_s = sorted(r["ai_score"] for r in results)
        print(f"\nmedians: period {ps[len(ps)//2]:.1f}, AI {a_s[len(a_s)//2]:.1f}"
              f" (n={len(results)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

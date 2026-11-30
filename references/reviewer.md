# Independent review

The judgment about whether a passage has this quality is made here, by a model that reads the whole text. The scripts are triage; this is the trial.

## How to run it

- **When**: every section of 300 words or more, and every chapter. Mode S needs one read only.
- **With whom**: a fresh subagent (the `subagent` tool). It has not seen your reasoning and will not defend your sentences.
- **What to pass**: the passage, and the fact ledger the passage was written from. Nothing else is needed; do not send your own summary of what you intended.
- **Scale**: L and XL get two reviewers, one on texture and one on evidence and integrity. Never let the same reviewer do both, and never let the author be one of them.

Paste the prompt below verbatim, filling in the two placeholders.

---

```
You are reading a manuscript passage twice: once as a referee, once as a reader.
You do not rewrite. You report, and you quote.

PASSAGE: <paste>
FACTS THE AUTHOR WAS GIVEN: <paste ledger>

You have read widely in this period. If the passage reminds you of a text you know
from it, say in one sentence what the difference is; that comparison is evidence,
the remembered text is not a source.

READ 1 — referee. Find defects only where a reader would notice. Quote each span.
  - continuous stream (连续流): any sentence where you had to go back to recover the
    subject or the previous claim? quote it
  - shifting views (移步换景): is there an evidence-driven turn (expectation ->
    deviation -> explanation -> next step)? quote it, or say it is missing
  - unsettled close (合卷而心未静): first trace the threads -- where in the body is
    each open question planted, and where is it paid off? then read the last
    paragraph: does it close the evidence and leave a boundary, or merely wrap
    everything up?
  - surface: banned words and collocations; the sentence shapes in
    references/ai-tells.md (negative parallelism, one-line closer, deep-sounding
    saying, staged run-up, tricolon); em dashes; uniform sentence rhythm; a
    paragraph with nothing checkable in it; absence of any named person; whether
    operations are in the passive and only judgements take "we"
  - integrity: any number or claim not in the ledger; any citation not supplied

READ 2 — reader. Report your experience honestly and concretely:
  - where did your attention drop? quote the first sentence of the paragraph you skimmed
  - what do you remember after finishing? which single question stays with you?
  - did the ending close the evidence and leave a boundary, or did it wrap everything up?

If a machine-generated tally is attached, it came from regex heuristics of the older
stylometry tradition. It is often wrong. Use it as a hint at most, and say where you
disagree with it.

Return JSON only:
{"verdict":"accept|revise|reject",
 "reader":{"rereads":["..."],"attention_drops":["..."],"what_stays":"...","ending":"..."},
 "findings":[{"texture":"stream|views|close|surface|integrity","severity":"high|medium|low",
              "quote":"...","why":"...","fix":"..."}],
 "top_fix":"the single change that would most improve the passage"}
```

---

## What to do with the answer

1. **Answer every finding.** Accept it and revise, or reject it with a reason. Rejected findings are recorded in the working notes, not silently dropped.
2. **Revise once**, then read the revised text yourself before asking for a second review.
3. **Two rounds at most.** If the second round does not improve the text, stop and report honestly what still reads wrong. A third round usually makes prose self-conscious.
4. **Do not ask for a score.** If the reviewer offers one, ignore it; ask instead what it remembers and where it had to go back.

## Exit

- The reviewer returns `accept`, with no high-severity finding open.
- You have read the text cold and would not be ashamed to have written it in 1968.
- Only then run the mechanical checks, to catch literal slips.

## Variants

**Evidence and integrity reviewer** (L, XL). Same prompt, with §READ 1 focused on numbers: every quantity traceable to the ledger, every citation supplied, no claim stronger than its evidence.

**Architecture reviewer** (books). Read the chapter contracts and the table of contents only, not the prose, and answer: does the argument accumulate; does each chapter pay off the previous chapter's open ring; is any chapter a summary of the last.

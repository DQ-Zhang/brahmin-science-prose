---
name: brahmin-science-prose
description: Use when drafting, rewriting, or reviewing English scientific prose (biology, biomedicine, genetics, biochemistry, microbiology) that should read like a mid-century American journal paper, when removing "AI flavor" from academic text, or when the user asks for 典雅/复古/波士顿婆罗门/老派学术文风. The judgment is made by an independent LLM reading the whole text; scripts supply literal facts only.
whenToUse: English academic drafting, rewriting or review in biology-adjacent fields; de-AI-flavoring manuscripts; imitating mid-century journal and essay prose; long-form theses split into chapters. Not for Chinese-language academic writing and not for fiction.
---

# Mid-century scientific prose — a writing workflow

Target: **a learned colleague sitting down to tell you what he saw** — restrained, concrete, ordered as the work happened, with a little erudition worn lightly.

**One principle governs every step.** Whether prose has this quality is decided by *reading it*, by a model that holds the whole text and reasons about what it is like to read. Counting words, sentence lengths and punctuation is pre-LLM stylometry: it can raise a suspicion, never settle one, and it is trivially gamed. Scripts here are triage for literal slips; they are not the judge.

## 0. Route the task

| Length | Mode | Loop |
| --- | --- | --- |
| a paragraph (≤300 w) | **S** | ledger → draft → read it back → fix |
| a section (300–1500 w) | **M** | ledger → draft → independent review → rewrite once → re-read |
| a paper (3–8k w) | **L** | per-section M loops → whole-paper read → review → revise → exit |
| thesis / book | **XL** | outline → chapter contracts → per-chapter L loop → cross-chapter read |

- **Reading comes first.** Mechanical checks run *after* a human-sense read, and only to catch literal slips.
- **At most two revision rounds**, then stop and report what still reads wrong.
- L and XL get two reviewers: one on texture (what reading is like), one on evidence and integrity.

## 1. Step 0 — build the ledger before writing

| Object | N | Condition | Observation | Control | Anomaly / failure |
| --- | --- | --- | --- | --- | --- |

Record the claim → evidence map, and for each claim the **expected versus found** pair (the raw material of §3.2). **If no data were supplied, do not invent them**: write `[needs: X]` and draft only what the evidence supports.

## 2. Step 1 — the four surface layers

These carry the weight. A reader notices them before anything else; no texture can repair them.

### 2.1 Ethos — what the writer is willing to claim

- **Restraint.** Never announce that the question matters; the reader judges that. No adjective raises the claim above the evidence.
- **Attribution.** Knowledge belongs to persons: whose strain, whose method, whose criticism. A citation names an author and takes a position on that author's view.
- **Courtesy.** Assume a learned reader. Explain nothing a colleague already knows; withhold nothing a colleague needs.
- Anchors from 954 papers: `we wish to thank` 57 times, `We are indebted to` 53, `This investigation was supported by` 497 (in 495 papers). `It is a pleasure to acknowledge`, which imitations reach for, occurs **nine** times. The working register is plainer than the legend.

### 2.2 Diction — which words are period-legal

- **Do not over-ban.** `furthermore` (15.9 per 100,000 words), `moreover` (10.7), `crucial` (1.25) and `comprehensive` (1.00) are period words. What marks a machine is position and density, not the word.
- **Absent from 5.4 million words**: `delve`, `leverage`, `nuanced`, `multifaceted`, `holistic`, `seamless`, `landscape`, `showcase`, `cutting-edge`, `groundbreaking`, `testament`, `sheds light on`, `paves the way`. **Near-absent**, and the count matters: `myriad` 3, `cornerstone` 1, `realm` 10, `invaluable` 29 in 5.4 million words.
- **One or two apt Latinate words per paragraph**, where a plainer word would lose a distinction (`hitherto`, `thereafter`, `in this connection`, `for the most part`). Density in the corpus: 1.16 per 1000 words in research papers, 1.87 in reviews. Denser reads as costume.
- **Extremes out**: `dramatically`, `unprecedented`, `completely`, `never`, `always`, `proves`, `undoubtedly`, `clearly demonstrates`.
- **Concrete nouns over abstractions**: a vendor, a strain, a quantity, a figure. Abstraction is what remains when nobody did the work.
- **The blacklist, by shape.** `references/ai-tells.md` catalogues the machine's fingerprints in classes: sentence shapes (negative parallelism, one-line closers, tricolons, staged run-ups, deep-sounding sayings), tiered vocabulary, paragraph-opening connectives, structural habits, and empty authority. Learn the **shapes**, not only the words: vocabulary turns over with each model release, the shapes persist. Run `style_check.py --ai` for a literal list, and read each hit in context before acting on it.

### 2.3 Syntax and punctuation — the sentence's behaviour

- **Length is not the signature; variation is.** Mean 23.5 words, median 21, ninetieth percentile 36, against 24.9 in modern papers: the same length. But the coefficient of variation is **0.61**, against 0.46 in 2015-24 papers and **0.23** in machine prose.
- **Semicolons bind two equal judgements**: about 5 per cent of sentences, 3.5 per 1000 words. Not one per paragraph, which is pastiche.
- **No em dash**: two occurrences in 5.37 million words.
- **Operations take the passive** (26.4 per 1000); **`we` is for judgement only** (`we believe`, `we cannot decide`, `we have been unable`) at 0.72 per 1000, against 5.8 in modern papers and 5.3 in machine prose. The common advice to use more `we` is a modern habit, not a period one.
- **Clause order follows the order of information**: conditions and concessions before the claim they limit; nothing inverted for emphasis.

### 2.4 Paragraph and argument — what a paragraph owes the reader

- **Ordered by the way things happened**, not by importance.
- **Sixty to eighty per cent fact and operation, twenty to forty per cent judgement**, the judgement immediately after its supporting fact.
- **One checkable particular per paragraph** (number with units, figure, strain, vendor and model, named person): the corpus averages 1.35 claims per 100 words.
- **No decorative trailing clause** (`, highlighting/suggesting…`): 0.10 per 100 words in the corpus, 1.09 in machine prose.
- **No summary ending**: 2.6 per cent of corpus paragraphs against 35 per cent of machine paragraphs.
- **Open on an observation in 25–40 per cent of paragraphs**, where the material offers one. The corpus manages 12 per cent; the target is deliberately higher.
- Paragraph shape: `known fact or previous result → what we did → what we saw → interpretation or boundary → short anchor sentence`.

### 2.5 Before you draft — call up what you already know

The corpus here is a sample, not the standard. Name three or four texts you already know that read the way this one should (mid-century papers; Medawar, Lewis Thomas, Eiseley; Jacob's or Wald's lectures; the 1953 DNA paper), and use them as tuning forks, not templates. Then read your own draft with a critic's ear: where the rhythm breaks, which sentence over-claims, where the irony does work. Recollection is for **register**, never evidence: do not quote, paraphrase or cite a remembered text, and never invent a citation.

## 3. Step 2 — the three textures, in the author's names

The three names are the author's own, drawn from Chinese literary criticism and carried into English prose: **连续流**, **移步换景**, **合卷而心未静**. Keep the Chinese names: they are the design. Full definitions, templates and misuses are in `references/textures.md`.

### 3.1 连续流 · Continuous stream — the reader never goes back

The subject of each sentence takes up the object or result of the one before it; verbs carry the logic; each sentence performs one cognitive act; a short sentence pins each experimental block; the qualifier matches the evidence (`observed` for results, `suggest` for interpretation). The test is physical: cover the previous sentence and see whether the subject is still recoverable.

### 3.2 移步换景 · Shifting views — one small turn at a time

In each section, build an expectation and break it once, with evidence (`However, not all…`, `Only when…`, `In rare cases…`). The turn must change the scale or condition of the observation, and the sentence after it signposts the next move (`To test whether…`, `We further tested…`). A "however" without evidence behind it is noise.

### 3.3 合卷而心未静 · Unsettled close — a debt paid over the whole text

Not a closing technique. An ending can only collect what the body has been leaving. Every section therefore runs a **closed chain and an open ring**: it settles the question it was given and leaves one thread explicitly in the reader's hand; each opening pays off the thread left by the one before. The close counts them: which are tied off, which remain, what would close them, what the closed ones make possible. Then it stops, on a short sentence. Before drafting a section, write two lines: *the debt inherited*, and *the thread I leave*.

## 4. Step 3 — independent review (this is the judgment)

For M and above, hand the passage to a **fresh subagent** with `subagent`; it has not seen your reasoning. The full referee and reader prompt, with its JSON schema, is `references/reviewer.md`; paste it verbatim, with the passage and the ledger.

Act on every high-severity finding and on the texture findings you agree with; record why you reject the rest. Re-read after revising.

**Exit criteria, in this order**: the reviewer accepts with no high-severity finding open; you have read it cold and would not be ashamed to have written it in 1968; only then run §5.

## 5. Step 4 — mechanical checks (triage only, never a verdict)

```powershell
python "<base>\scripts\style_check.py" <file>              # literal facts: banned hits, em dashes, counts
python "<base>\scripts\style_check.py" <file> --ai         # the blacklist: words, phrases, sentence shapes
python "<base>\scripts\style_check.py" <file> --para        # heuristic triage: claim density, decoration
python "<base>\scripts\style_check.py" <file> --texture     # heuristic triage of the three textures
```

These list literal facts and heuristic hints. They cannot tell you whether a paragraph reads well. **Never optimise against these numbers, and never let one of them overrule a careful reading.**

## 6. Step 5 — the twelve questions

① does the opening announce importance? ② any hard AI words, and any of the shapes (not X but Y, tricolon, staged run-up)? ③ *sheds light on / paves the way*? ④ em dashes? ⑤ do the semicolons bind equal judgements, or decorate? ⑥ does sentence length follow the thought? ⑦ is the body carried by operations in the passive? ⑧ is `we` reserved for judgements? ⑨ does each paragraph contain something checkable? ⑩ is anyone named? ⑪ does the close name what is unresolved? ⑫ report to colleagues, or pitch to reviewers?

## 7. Long form — split before writing

1. **Outline**: one line per chapter, the claim and the evidence.
2. **Chapter contract** before drafting: purpose; claims; evidence; opening move; closing ring; the question of the previous chapter it pays off.
3. **Per-chapter loop**: ledger → draft → independent review → rewrite.
4. **Cross-chapter read** (once, as a reader): terminology; each opening paying off the previous ring; rhythm not repeating chapter after chapter; no chapter a summary of the last.
5. **Two reviewers at the end**: one on architecture, one on texture.

Do not draft a book and then add texture. Texture is fixed at chapter-contract time.

## 8. Resources

| File | Contents |
| --- | --- |
| `references/textures.md` | The three textures in full: mechanisms, templates, misuses; section table; corpus reality |
| `references/ai-tells.md` | The blacklist by shape: sentence patterns, tiered vocabulary, openers, structural habits, replacement table |
| `references/reviewer.md` | The full independent-review prompt and its JSON schema |
| `references/rationale.md` | Evidence and wrong turns (Chinese; for the human maintainer) |
| `references/anatomy.md` | Twelve period devices with quotations |
| `references/guide.md` | Lexicon, punctuation discipline, paragraph specification, revision |
| `references/phrases.md` | 30 idiom patterns + 10 templates + 70 period phrases with `doc_id` |
| `references/evidence.md` / `rewrite.md` | Register figures; AI→1965 rewrite demonstrations |
| `scripts/style_check.py` | Literal facts, plus heuristic triage (`--para`, `--texture`) |
| `assets/sample_*.txt` | Positive and negative samples for checking the scripts still run |

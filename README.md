# Brahmin Science Prose

> **连续流。移步换景。合卷而心未静。**
>
> *Continuous stream. Shifting views at every step. Reading finished, mind unsettled.*

A skill for agents that must set English scientific prose in the register of the American journals of 1960 to 1975. The three lines above are its highest layer, and they are the author's own, borrowed from Chinese literary criticism; the layers beneath them are what carries the weight, and they are the subject of most of this page.

## What this is

Not a checker, and not a list of substitutions. A procedure: build a ledger of facts before writing, draft under a set of constraints, draft for the textures, hand the text to an independent reader, revise within a fixed budget, and stop.

The distinction matters. In 2026 we built a full stylometric apparatus around this register, a corpus of 954 papers and 5.4 million words with frequencies, sentence lengths and punctuation ratios, and then measured it against the thing it was meant to detect. Forty genuine paragraphs from 1965 scored level with twenty machine-written ones; a hollow pastiche written to satisfy the metrics scored above both. Any number a model can see becomes a target, and a text written to a target is a forgery. The judgment was therefore moved to where it belongs: to a model that holds the whole text and reasons about what it is like to read. The scripts remain as triage for literal facts, and none of them may overrule a careful reading.

## The register, in six layers

A style is not one thing. The layers below run from what the writer is willing to claim, through the words and the sentence, down to the paragraph and the whole text. The lower layers are the ones a reader notices first, and the higher ones are useless if the lower ones are wrong.

### 1. Ethos: what the writer is willing to claim

Three dispositions, and they are not ornaments:

- **Restraint.** Importance is not announced; it is left for the reader to judge. No adjective raises the claim above what the evidence supports.
- **Attribution.** Knowledge belongs to persons: whose strain, whose method, whose criticism. A citation names an author and takes a position on that author's view.
- **Courtesy.** The reader is assumed to be learned. Nothing is explained that a colleague would already know, and nothing is withheld that a colleague would need.

Measured in the corpus: `we wish to thank` 57 times, `We are indebted to` 53, `This investigation was supported by` 497 times in 495 papers. `It is a pleasure to acknowledge`, which modern imitations reach for, occurs nine times in 954 papers. The working register is plainer than the legend.

### 2. Diction: which words are period-legal

The vocabulary is broader than the modern ban-list suggests, and narrower.

- **Do not over-ban.** `furthermore` (15.9 per 100,000 words), `moreover` (10.7), `crucial` (1.25) and `comprehensive` (1.00) are period words. What marks a machine is position and density: one Furthermore at the head of every paragraph.
- **Never present.** `delve`, `leverage`, `nuanced`, `multifaceted`, `holistic`, `seamless`, `landscape`, `showcase`, `cutting-edge`, `groundbreaking`, `testament`, `sheds light on`, `paves the way`: zero occurrences in 5.4 million words. The near-misses are counted too, because "zero" would be a lie: `myriad` 3, `cornerstone` 1, `realm` 10, `invaluable` 29.
- **Latinate, sparingly and aptly.** One or two per paragraph, used where a plainer word would lose a distinction (`hitherto`, `thereafter`, `in this connection`, `for the most part`). Density: 1.16 per 1000 words in research papers, 1.87 in review essays. Denser than that reads as costume.
- **Extremes out.** `dramatically`, `unprecedented`, `completely`, `never`, `always`, `proves`, `undoubtedly`, `clearly demonstrates`.
- **Concrete nouns over abstractions.** A vendor, a strain, a quantity, a figure. The abstraction is what is left when nobody did the work.

### 3. Syntax and punctuation: the sentence's behaviour

- **Sentence length is not the signature.** Mean 23.5 words, median 21, ninetieth percentile 36. Modern papers are the same length. What differs is variation: the coefficient of variation is 0.61 against 0.46 in 2015-2024 papers and 0.23 in machine prose. Long and short by turns; the length follows the thought.
- **Semicolons bind two equal judgements.** They occur in 5.3 per cent of sentences, 3.5 per 1000 words. Not one per paragraph, which is pastiche; roughly one where two judgements belong in a single breath.
- **No em dash.** Two occurrences in 5.4 million words.
- **Operations take the passive**, 26.4 per 1000 words. The old papers are not more personal than ours; they are more impersonal in exactly the places where impersonality is correct.
- **`we` is for judgement only**: `we believe`, `we cannot decide`, `we have been unable`. Density 0.72 per 1000 words, against 5.8 in modern papers and 5.3 in machine prose. The common advice to use more `we` is a modern habit, not a period one.
- **Clause order follows the order of information**, not the order of emphasis. Conditions and concessions come before the claim they limit; nothing is inverted for effect.

### 4. Paragraph and argument: what a paragraph owes the reader

- **Ordered by the way things happened**, earlier to later, surface to depth, particular to general, not by importance.
- **Sixty to eighty per cent fact and operation, twenty to forty per cent judgement**, and every judgement sits immediately after the fact that supports it.
- **One checkable particular per paragraph**: a number with units, a figure reference, a strain, a vendor and model, a named person. The corpus averages 1.35 checkable claims per 100 words.
- **No decorative trailing clause.** `, highlighting the importance of` and its family: 0.10 per 100 words in the corpus, 1.09 in machine prose.
- **No summary ending.** 2.6 per cent of corpus paragraphs end on a summary formula, against 35 per cent of machine paragraphs.
- **Open on an observation in a quarter to a third of paragraphs**, where the material offers one. The corpus manages 12 per cent; the target is deliberately higher.

### 5. Section: what each part of a paper does

| Section | What it does |
| --- | --- |
| Introduction | What is known, with names; what is unsettled, down to which step; what was done, in one sentence. No announcement of importance |
| Methods | Past tense, passive; every noun phrase answerable by which one, how much; no standard conditions, no appropriate methods |
| Results | Observations in the passive, inferences with indicate and suggest; figure guide-sentences specific; no interpretation here |
| Discussion | The finding restated, not its importance; comparison with named predecessors; limits understated; closes on the open question |
| Acknowledgements | The person, the contribution, the courtesy |

### 6. 连续流 · 移步换景 · 合卷而心未静: the texture

The three names are the author's, taken from Chinese literary criticism and carried into English. They are the highest layer, and they cannot repair a broken lower one.

**连续流 (continuous stream).** The reader never has to go back. Each sentence's subject takes up the previous sentence's object or result; verbs carry the logic; one cognitive act per sentence; a short sentence pins each experimental block.

**移步换景 (shifting views at every step).** Attention is managed by small, evidence-driven turns: build an expectation, break it once with a result or a condition, explain, and signpost the next move. A turn changes what the reader is looking at, not merely the connective.

**合卷而心未静 (reading finished, mind unsettled).** This is not a closing technique, and it is the one most easily misread. An ending can only collect what the body has been leaving. Every section therefore runs a closed chain and an open ring: it settles the question it was given and leaves one thread explicitly in the reader's hand. Each opening pays off the thread left by the one before, so the paper accumulates a bundle of threads rather than a stack of conclusions. The close counts them: which are tied off, which remain, what would close them, what the closed ones now make possible. Then it stops, on a short sentence. A section that leaves nothing owes the paper its unsettledness, and no ending can repay that.

## The fingerprints of the machine

Over the six layers sits a blacklist. It is compiled from Wikipedia's *Signs of AI writing*, the ContentBeta 300-word list, and several maintained tell-catalogues, then checked against the corpus wherever a judgement could be tested. Its organization is deliberate: **the shapes matter more than the words**, because vocabulary turns over with every model release while the structural habits persist.

- **Sentence shapes.** Negative parallelism (`It is not X, it is Y`), the one-line closer (`That is the real win`), the deep-sounding saying (`At its core`), the staged run-up (`Let us dive in`), the tricolon reflex, the rhetorical question pair. These are the strongest tells, and each has a repair rather than a ban.
- **Vocabulary, in three tiers.** Never (`delve`, `leverage`, `tapestry`, `testament`); density-limited (`crucial`, `comprehensive`, `robust`, once per thousand words); period-legal (`furthermore`, `moreover`, which the corpus used at 15.9 and 10.7 per 100,000 words). Banning the third tier produces the tic of a writer afraid of his own vocabulary.
- **Position.** A paragraph that opens with `Moreover` is the tell, not the word. Empty authority (`studies show`), the nominal copula (`serves as` for `is`), and significance inflation (`plays a crucial role`) complete the list.

Three rules govern its use. Density, not presence: one `underscore` in two thousand words is fine, six are disqualifying. Position over word. And it is not an authorship test: a hit justifies editing a sentence on its merits, and proves nothing about who wrote it. `references/ai-tells.md` holds the full catalogue, the replacement table, and the measured zero-counts.

## What the corpus can and cannot say

Three layers were assembled for measurement and kept locally: 954 research papers from *PNAS*, *JBC*, *JCI* and the ASM journals, 1960 to 1979, 5.4 million words; 155 review essays; and 21 Nobel lectures in physiology or medicine, 1945 to 1978, used only for opening and closing moves. None of it is redistributed here. The lectures are read on nobelprize.org and analysed locally; quotations in the reference files are single sentences, each with a document id so that it can be traced back to the page.

What the corpus cannot do is say whether prose is good. It was measured against two comparison sets, modern papers and machine-written paragraphs, and the figures are in `references/evidence.md` for anyone who wants to argue with them. One conclusion was retracted after recalculation, a correlation between semicolons and human ratings that proved to be an artefact of eleven data points. It is recorded rather than quietly dropped, because the error is instructive: with a sample that small, a correlation is a rumour.

## Architecture

```
SKILL.md                 the workflow: routing, ledger, ten moves, texture pass,
                         independent review, mechanical checks, long-form splitting
references/
  textures.md            the three textures in full: mechanisms, templates, misuses
  ai-tells.md            the blacklist by shape: patterns, tiered vocabulary, repairs
  reviewer.md            the independent-review prompt and its JSON schema
  anatomy.md             twelve period devices, with quotations
  guide.md               lexicon, punctuation discipline, paragraph specification
  phrases.md             thirty idiom patterns, ten sentence templates, seventy
                         period phrases, each with a document id
  evidence.md            three-way register figures: 1960-79, 2015-24, machine prose
  rewrite.md             worked rewrites, machine prose to 1965
  rationale.md           the evidence and the wrong turns (Chinese; for the maintainer)
scripts/
  style_check.py         literal facts, plus triage modes --para and --texture
  texture.py             heuristic proxies, labelled as such
  para_metrics.py        claim density, decorative clauses, closing formulae
  style_metrics.py       register metrics and the calibrated rubric
  rubric.json            thresholds and corpus percentiles
assets/
  sample_*.txt           one good sample and one bad, to check the scripts still run
```

The skill is a directory bundle, discovered and reloaded by the harness without a restart.

## Install

Copy the directory into the user-level skill root, which is scanned for every project:

```powershell
git clone https://github.com/DQ-Zhang/brahmin-science-prose "$HOME\.dsh\skills\brahmin-science-prose"
```

Or, from the author's working copy, which holds the corpus and the builder:

```powershell
python scripts\build_skill.py        # assembles this bundle from the working copy
```

Verify that it is discoverable and that the checker runs from an unrelated directory:

```powershell
python "$HOME\.dsh\skills\brahmin-science-prose\scripts\style_check.py" `
       "$HOME\.dsh\skills\brahmin-science-prose\assets\sample_ai.txt" --para
```

A correct installation reports a failing gate on the machine-written sample: no checkable claims, dense period tics.

## Use

The skill routes itself by length: a paragraph gets a short loop, a section gets one independent review, a paper gets a review per section plus a whole-paper reading, and a thesis or a book is split into chapters with written contracts before any drafting begins.

```powershell
# literal facts and triage, after you have read the text yourself
python "<base>\scripts\style_check.py" draft.md
python "<base>\scripts\style_check.py" draft.md --para
python "<base>\scripts\style_check.py" draft.md --texture
```

The judgment comes from the reviewer prompt in `references/reviewer.md`: a fresh subagent, given the passage and the ledger, asked to read twice, once as a referee and once as a reader, and to report where it had to go back, where its attention dropped, and what stayed with it after the end.

The exit conditions, in this order: the reviewer accepts with no high-severity finding open; the writer has read the text cold and would not be ashamed to have written it in 1968; only then are the mechanical checks run, to catch literal slips.

## Design principles

1. **Judgment by reading.** A number can raise a suspicion; it cannot settle one. Scripts are triage, never the judge.
2. **Facts before prose.** A ledger of objects, quantities, conditions, controls and failures is written before the first sentence. If no data were supplied, the skill writes `[needs: X]`; it does not invent a number.
3. **Targets beyond the corpus.** The papers of 1960 to 1979 are a sample of the register, not its ceiling. Only ten per cent state a limitation in the closing paragraph.
4. **Two rounds, then honesty.** Revision is bounded. If the second round does not improve the text, the skill stops and reports what still reads wrong.
5. **No imitation without content.** A paragraph that satisfies every surface rule but checks nothing is a forgery, and the workflow is built to catch exactly that.

## A note on this document

This page is written in the register it describes, and under the same constraints: no em dashes, no marketing verbs, semicolons where two judgements belong in one breath, and an ending that states a limit rather than a hope. It is short on purpose. The skill is the argument; this page is only the door.

## License

Dual, by content type, because code and prose want different terms:

- **Code** (`scripts/`, and the sample files in `assets/`): MIT. See `LICENSE`.
- **Prose and documentation** (`README.md`, `SKILL.md`, `references/`): CC BY 4.0, so that the writing can be quoted, taught and built upon. See `LICENSE-prose`.

The corpus is not distributed here. The quotations in `references/phrases.md` are single sentences, each carrying the document id it came from.

---

*The three textures were formulated by Zhang Dingqi, who asked for classical Chinese literary thought to be brought to bear on modern English scientific writing. The apparatus around them was built with an agent in 2026, and then partly dismantled when the measurements proved less trustworthy than the reading.*

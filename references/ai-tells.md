# The machine's fingerprints, and how to remove them

A blacklist for prose that must not read as model output. It is a list of **shapes**, not only words: vocabulary turns over with every model release, while the structural habits persist. Compiled from Wikipedia's *Signs of AI writing* (WikiProject AI Cleanup, CC BY-SA), the ContentBeta 300-word list, and several maintained tell-catalogues in the open-source humanize/anti-slop projects, then checked against the 5.37 million words of the 1960–79 corpus where a judgement could be tested.

**Three rules govern its use.**

1. **Density, not presence.** Every item here can appear in good human prose. One `underscore` in two thousand words is fine; three is a tell; six is disqualifying. What betrays a machine is the *rate*, and above all the *co-occurrence* of several patterns in one passage.
2. **Position matters more than the word.** `furthermore` and `moreover` are period-legal in this register (15.9 and 10.7 per 100,000 words in the corpus). What marks a machine is a paragraph that *opens* with one, four paragraphs running.
3. **This is not an authorship test.** Presence of a pattern justifies editing a sentence on its merits; absence proves nothing. Never accuse an author on the strength of a list.

---

## I. Sentence shapes (the strongest tells)

### 1. Negative parallelism, and its split form
`It's not X, it's Y.` · `not just X but Y.` · `not only X but also Y.` · `X rather than Y.` · `This doesn't mean X. It means Y.` · `No X. No Y. Just Z.`
The negative half denies something nobody claimed, so the positive half sounds larger than it is. Weight is added, no information is.

**Repair:** keep a contrast only where the negative half corrects a belief the reader actually holds, and where both halves carry content. Otherwise state Y and delete the denial.

### 2. The one-line closer
A one-sentence paragraph that restates the paragraph above: `That is the real win.` · `Read that again.` · `Let that sink in.` · `That is the whole point.`
**Repair:** delete it, or replace it with a fact that was not already stated.

### 3. The deep-sounding saying
`At its core…` · `The real question is…` · `What really matters is…` · `X is the language of Y` · `X becomes a trap` · `X is not a tool, it is a mindset.`
An ordinary claim dressed as a hidden truth. The dressing adds no detail.
**Repair:** write the specific claim the saying gestures at. If there is none, delete.

### 4. The staged run-up
`Let us dive in.` · `Here is the thing:` · `What nobody tells you is…` · `The part everyone misses is…` · `Without further ado.`
The writer announces the point instead of making it.
**Repair:** make the point in the first sentence.

### 5. The tricolon reflex
Three coordinated items, often with ascending length: `clear, concise, and actionable`. Tricolon is an ancient and legitimate device, used **sparingly** for emphasis; a machine uses it by default, several times a page.
**Repair:** keep one per piece at most, and only where the three items are genuinely parallel. Otherwise cut to two, or write the list as a sentence with facts in it.

### 6. The false range
`from the Big Bang to dark matter` · `from small startups to global enterprises`. A range whose two ends do not lie on one scale, used to imply breadth.
**Repair:** name the actual instances, or drop the range.

### 7. The rhetorical question pair
`Why does this matter? Because…` · `So what does this mean?` · `But what does X actually look like?`
A staged conversation with a reader who did not ask.
**Repair:** state the answer directly; let the reader ask.

---

## II. Vocabulary

### Tier 1 — absent or near-absent from the corpus

**Zero occurrences in 5.4 million words** (954 papers): `delve` · `leverage` (verb) · `nuanced` (filler) · `multifaceted` · `holistic` · `seamless` · `landscape` (figurative) · `showcase` · `cutting-edge` · `game-changer` · `groundbreaking` · `state-of-the-art` · `testament`
**Zero occurrences as phrases**: `sheds light on` · `paves the way` · `plays a crucial role`
**Rare, and rare is the point** (`n` in 5.4 million, rate per 100,000): `cornerstone` 1 (0.02) · `myriad` 3 (0.05) · `tapestry` 1 (0.02) · `harness` 2 (0.04) · `paramount` 7 (0.13) · `realm` 10 (0.18) · `invaluable` 29 (0.53) · `plays a pivotal role` 1 · `a growing body of` 1
Compare the modern habit: a single 800-word machine-written paragraph routinely carries `invaluable` or `myriad` more often than the whole corpus does.

### Tier 2 — density-limited (a period paper may use them once)
`crucial` (1.25 per 100,000 in the corpus) · `comprehensive` (1.00) · `pivotal` · `robust` · `intricate` · `meticulous` · `underscore` · `foster` · `utilize` (say *use*) · `facilitate` (say *allow*, *make possible*) · `encompass` · `transformative` · `revolutionize` · `vibrant` · `profound` · `remarkable` · `unprecedented` · `striking` (1 per 5.37 million)
Rule: one per thousand words at most, and never two in one paragraph.

### Tier 3 — period-legal, do not over-ban
`furthermore` (15.9 per 100,000) · `moreover` (10.7) · `notable` · `considerable` · `appreciable` · `marked` · `invariably` · `hitherto` · `thereafter`
These are the register. Banning them produces the tic of a writer afraid of his own vocabulary.

---

## III. Openers and connectives

Sentence- or paragraph-initial, in this order of suspicion:
`Moreover,` · `Furthermore,` · `Additionally,` · `Interestingly,` · `Notably,` · `Importantly,` · `Crucially,` · `Indeed,` · `Overall,` · `In conclusion,` · `It is worth noting that` · `It is important to note that` · `It should be noted that`
Period-legal in mid-sentence, and in moderation at the head of a paragraph. The tell is a **paragraph-opening connective every few paragraphs**: the argument is being signposted instead of advanced.

---

## IV. Structure and formatting

- **Bullets, numbered lists, bold lead-ins, and `**Term:** definition` blocks in running prose.** The period wrote continuous paragraphs; lists are a documentation habit.
- **Heading in title case, or a heading for every third paragraph.** Over-segmentation.
- **The Introduction / Body / Conclusion template**, with a summary paragraph that restates the introduction, and a closing paragraph that lists applications.
- **`Firstly, Secondly, Thirdly`**, or any enumerated signposting of an argument that should carry itself.
- **The both-sides ending**: `Despite these challenges, the future looks bright.`
- **A closing sentence that looks forward** (`Only time will tell.`) or that inflates significance (`This work opens new avenues.`).

---

## V. Vagueness and empty authority

`studies show` · `research suggests` · `experts agree` · `many believe` · `it is widely recognized` · `in many ways` · `to some extent` · `arguably` (as filler) · `it could be argued` · `one might argue` · `it is generally accepted`
Also the empty copula: `serves as` · `stands as` · `functions as` · `acts as`, where `is` would do.
**Repair:** name the study, or state the claim as the writer's own; replace `serves as` with `is`.

---

## VI. Hedging that hides rather than limits

`may potentially` · `might possibly` · `could potentially` · `it is possible that` stacked two deep.
A period hedge *limits* a claim (`probably`, `apparently`, `in most instances`); a machine hedge *avoids* one. Remember the measured difference: the corpus uses tentative adverbs (`probably`, `apparently`, `presumably`) at 8.1 per thousand words, machine prose at 2.5, and stacks modals instead.

---

## VII. Academic-specific tells

`This study aims to` · `The purpose of this paper is to` · `In this paper, we` · `Taken together,` · `Overall, this study demonstrates` · `These findings suggest` (period-legal in moderation; the corpus uses `the data indicate` and `these results suggest` at 6.9 per 100,000, so the phrase is not the problem, the *formulaic position* is) · `In conclusion, this study provides valuable insights` · `lays the foundation for future research` · `opens new avenues for`

---

## VIII. Replacement table

| Machine shape | Period-legal move |
| --- | --- |
| `It's not X, it's Y` | State Y, then the evidence for Y |
| `plays a crucial role in` | `is required for`, `acts at`, `determines` |
| `sheds light on` | `shows why`, `indicates`, `accounts for` |
| `paves the way for` | `makes possible`, `allows` |
| `a growing body of evidence` | `several studies (Smith 1964; Jones 1967)` |
| `delve into` | `examine`, `take up`, `ask` |
| `serves as` | `is` |
| `utilize` | `use` |
| `facilitate` | `allow`, `make possible` |
| `demonstrates` | `shows`, `indicates` |
| `in the realm of` | `in` |
| `Overall,` | (delete; put the fact last) |
| `It is important to note that` | (delete; state it) |
| `robust` | `reproducible`, `stable` (or delete) |

---

## IX. What was tested, and how

- **Counts** were taken over the 954 papers of the corpus (5.4 million words), exact match, case-insensitive, word-bounded. Thirteen of the tier-1 words score zero; the rest are listed with their counts above, because "zero" would have been a lie for `realm` (10) and `invaluable` (29).
- **Pattern rates**, measured with the same regular expressions the checker uses: corpus median **0.12 hard shapes per 1000 words** (p90 0.70, max 1.48, n=120 papers); machine-written samples median **7.58** (max 22.35, n=20). That is a factor of sixty. The regexes cannot see paraphrase, so the true separation is wider still.
- **Density figures** for tier 2 come from the same corpus, per 100,000 words.
- **Pattern detection** in the checker (`style_check.py --ai`) uses regular expressions and is therefore **a hint, not a verdict**: it will miss paraphrases and will over-flag legitimate uses. Read the flagged span before acting on it; the reviewer in `reviewer.md` is the judge.

Sources, for the record: [Wikipedia:Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) · [ContentBeta, 300+ words overused by AI](https://www.contentbeta.com/blog/list-of-words-overused-by-ai/) · [armory detection-patterns](https://github.com/Mathews-Tom/armory/blob/main/skills/humanize/references/detection-patterns.md) · [anti-ai-slop-writing banned words](https://github.com/jalaalrd/anti-ai-slop-writing) · [humanise-text-skill structural tells](https://github.com/199-biotechnologies/humanise-text-skill) · [agent-skills sentence-structure tropes](https://github.com/joshuadavidthomas/agent-skills)

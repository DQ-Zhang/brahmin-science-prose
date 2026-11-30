"""Lexicons for style measurement.

Three lists, and the distinction is the whole point:

  PERIOD_*   constructions that mark the 1960-79 register; presence raises the score.
  AI_STRICT  words that occur ~never in the 1960-79 corpus but are diagnostic of
             current LLM prose; presence lowers the score.
  AI_SOFT    words that the period corpus did use, but that current LLM prose
             over-uses.  Small weight only -- flagging them hard would punish
             authentic period prose.  ("elucidate", "foster" and "underscore" are
             here, not in AI_STRICT: they are ordinary 1960s vocabulary.)
"""

PERIOD_ARCHAIC = [
    "hitherto", "heretofore", "inasmuch as", "insofar as", "whence", "whereby",
    "thereby", "notwithstanding", "perforce", "invariably", "appreciable",
    "markedly", "in this connection", "by the same token", "in the light of",
    "of necessity", "at present", "as yet", "to date",
]

PERIOD_LITOTES = [
    "not without", "hardly surprising", "we cannot exclude", "we cannot rule out",
    "we have been unable to", "it would be unwise", "it would be premature",
    "we are at a loss", "it is not clear to us", "it is difficult to",
    "unlikely to be", "remains obscure", "remains to be", "we do not know why",
    "it should be noted",
]

# The 1960s hedge is an adverb of manner, not a statistical verb: probably,
# apparently, presumably, seemingly, it seems, appears to.  Modern and AI prose
# replace these with "likely"/"suggest", so this family is a positive period
# marker (8.1 per 1k in the corpus vs 2.5 in AI samples, on a length-matched basis).
PERIOD_TENTATIVE = [
    "probably", "apparently", "presumably", "seemingly",
    "it seems", "it would seem", "appear to", "appears to", "appeared to",
    "would appear", "perhaps", "as far as we can tell", "as far as we know",
]

PERIOD_ACK = [
    "it is a pleasure to acknowledge", "it is a pleasure to thank", "we are indebted to",
    "the authors are indebted", "the authors wish to thank", "the authors wish to express",
    "we wish to thank", "we wish to acknowledge", "are grateful to", "is grateful to",
    "for his generous gift", "for her generous gift", "for helpful criticism",
    "for his continued interest", "for her continued interest", "technical assistance of",
    "for many helpful discussions", "for his interest and encouragement",
]

PERIOD_ATTRIBUTION = [
    "as dr.", "as professor", "pointed out to us", "following the method of",
    "following the procedure of", "in the hands of", "personal communication",
    "unpublished data", "we are grateful to dr",
]

PERIOD_EPISTEMIC = [
    "the data indicate", "the data suggest", "these results indicate",
    "these results suggest", "it is tempting to speculate", "there is no reason to suppose",
    "we infer", "this suggests that", "it may be that", "one may suppose",
    "it seems reasonable to infer", "it seems probable",
]

PERIOD_CONCRETE = [
    "purchased from", "obtained from", "difco", "sigma chemical", "worthington",
    "per cent", "per ml", "at 4 c", "model e", "inc.,",
]

PERIOD_LATIN_RHETORICAL = [
    "prima facie", "a fortiori", "inter alia", "mutatis mutandis", "in toto",
    "ipso facto", "pari passu", "in vacuo",
]

# --- AI tells ---------------------------------------------------------------
AI_STRICT = [
    "delve", "leverage", "nuanced", "multifaceted", "holistic", "seamless",
    "testament", "cornerstone", "myriad", "realm", "landscape", "showcase",
    "harness", "cutting-edge", "game-changer", "groundbreaking",
    "state-of-the-art", "invaluable", "paramount",
]

AI_SOFT = [
    "elucidate", "foster", "underscore", "paradigm", "intricate", "robust",
    "pivotal", "comprehensive", "crucial",
]

AI_PHRASES = [
    "sheds light on", "shed light on", "paves the way", "pave the way",
    "plays a crucial role", "plays a pivotal role", "plays a vital role",
    "a growing body of", "it is important to note", "it is worth noting",
    "in recent years", "has attracted considerable attention",
    "holds promise", "unlock the potential", "at the forefront",
    "a comprehensive understanding", "in today's", "ever-evolving",
]

AI_SUBJECTS = [
    r"this study (demonstrates|shows|reveals|provides|offers|highlights|suggests)",
    r"these (findings|results|data) (demonstrate|show|reveal|provide|highlight)",
    r"it (can|may) be (concluded|argued|inferred) that",
    r"our (study|findings|results) (demonstrate|show|reveal|provide|highlight)",
]

# closing formulas carry the tell only when they close the text
AI_CLOSERS = [
    "in conclusion", "taken together", "overall,", "to sum up", "in summary",
]

HEDGE_STACKS = [
    "may potentially", "might possibly", "could potentially", "may arguably",
    "potentially could", "might potentially",
]

PERSON_TITLES = r"\b(?:Dr\.|Prof\.|Professor|Mr\.|Mrs\.|Miss)\s+[A-Z][a-zA-Z\-']+"

# markdown-only, and only as a *block* of >=2 items: a single line starting with
# "- " in an OCRed 1960s page is a dash or a hyphen, not a list.
BULLET_BLOCK = r"(?m)^[-*•]\s+\S.*\n(?:[-*•]\s+\S.*\n)+"
BOLD = r"\*\*[^*]+\*\*"
HEADING = r"(?m)^#{1,6}\s"


# --- the blacklist, in classes ----------------------------------------------
# See references/ai-tells.md.  Tier 1 (AI_STRICT) is never used in the corpus;
# tier 2 (AI_DENSITY) is period-legal in small amounts and a tell in bulk.
AI_DENSITY = [
    "crucial", "comprehensive", "pivotal", "robust", "intricate", "meticulous",
    "underscore", "foster", "utilize", "utilise", "facilitate", "encompass",
    "transformative", "revolutionize", "revolutionise", "vibrant", "profound",
    "remarkable", "unprecedented", "striking", "paradigm", "game-changing",
]

AI_ACADEMIC = [
    "this study aims", "this study seeks", "the purpose of this paper",
    "the purpose of this study", "in this paper, we", "in this study, we",
    "taken together", "overall, this study", "these findings suggest",
    "opens new avenues", "lays the foundation for future", "shed light on the",
]

# Sentence-initial connectives.  The word is period-legal in mid-sentence; a
# paragraph that opens with one, four paragraphs running, is the tell.
AI_OPENERS = (
    r"(?:^|[.?!]\s)(Moreover|Furthermore|Additionally|Interestingly|Notably|"
    r"Importantly|Crucially|Indeed|Overall|In conclusion)\b"
)

# Sentence shapes.  Each entry: (key, regex, how to repair it).
# Patterns that are shown but never scored: they fire in good period prose too
# (tricolons are ordinary in 1960s methods sections), so counting them would
# punish the register we are imitating.
AI_PATTERN_CANDIDATES = {"tricolon", "rhetorical question"}

AI_PATTERNS = [
    ("negative parallelism",
     r"\bnot\s+(?:just|merely|only|simply)\b[^.!?]{2,90}\bbut\b",
     "state Y and delete the denial, unless the denial corrects a real belief"),
    ("split negative parallelism",
     r"(?:it|this|that)(?:'s| is)\s+not\b[^.?!]{2,70}[.?!]\s+(?:it|that|this)(?:'s| is)\b",
     "same; the two-sentence form is the loudest version of the tell"),
    ("contracted negative parallelism",
     r"\b(?:is|are|was|were)n'?t\s+(?:just|merely|only)\b",
     "same"),
    ("not only ... but also",
     r"\bnot\s+only\b[^.?!]{2,120}\bbut\s+also\b",
     "keep one polarity, and only when the second half adds a fact"),
    ("tricolon",
     r"\b([A-Za-z][a-z]{2,}),\s+([A-Za-z][a-z]{2,}),\s+and\s+([A-Za-z][a-z]{2,})\b",
     "candidate only: keep one triple per piece, cut the rest to two items"),
    ("deep-sounding saying",
     r"\b(?:at its core|at the core|the real question is|what really matters|"
     r"the heart of the matter|in essence|the bottom line is)\b",
     "write the specific claim the saying gestures at, or delete it"),
    ("staged run-up",
     r"\b(?:let'?s (?:dive|explore|unpack)|here'?s the thing|without further ado|"
     r"what nobody tells you|the part (?:most people|everyone) (?:misses|gets wrong))\b",
     "make the point in the first sentence"),
    ("empty authority",
     r"\b(?:studies|research|evidence)\s+(?:show|shows|suggest|suggests|indicate|indicates)\b"
     r"|\bexperts\s+(?:agree|say|believe)\b|\bit is widely (?:recognized|known|accepted)\b"
     r"|\bmany (?:believe|argue|think)\b",
     "name the study, or state the claim as your own"),
    ("nominal copula",
     r"\b(?:serves|served|serving|stands|stood|functions|functioned|acts|acted)\s+as\b",
     "use 'is'"),
    ("significance inflation",
     r"\b(?:plays? (?:a )?(?:crucial|pivotal|vital|key|central|significant) role"
     r"|is a testament|sheds? light on|paves? the way|opens? new avenues"
     r"|lays? the foundation)\b",
     "say what it does: is required for, allows, accounts for"),
    ("rhetorical question",
     r"(?:^|[.?!]\s)(?:But\s+)?(?:why|what|how)\s+(?:does|do|is|are|would|could|should)\b[^.?]{5,80}\?",
     "candidate only: state the answer and let the reader ask"),
]

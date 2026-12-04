"""Retrieval engine for the SatOps AI Assistant.

This is deliberately simple and fully offline: the user question is tokenised,
each knowledge-base entry is scored by weighted keyword overlap (a TF-style
score across the entry's keyword, topic, question and answer fields), and the
best-scoring entry is returned. If the best score is below a confidence
threshold, the engine says so honestly and suggests topics it can answer.

No external APIs, no machine-learning models, no third-party packages --
Python standard library only.
"""

import math
import re
from collections import Counter

from knowledge import ENTRIES

# Words that carry no topical signal.
STOPWORDS = {
    "a", "an", "the", "is", "are", "was", "were", "be", "been", "being",
    "what", "why", "how", "when", "where", "which", "who", "whom",
    "do", "does", "did", "can", "could", "should", "would", "will",
    "i", "you", "he", "she", "it", "we", "they", "me", "my", "your",
    "of", "in", "on", "at", "to", "for", "with", "by", "from", "as",
    "and", "or", "but", "if", "then", "so", "than", "that", "this",
    "there", "here", "into", "about", "between", "during", "before",
    "after", "over", "under", "much", "many", "more", "most", "very",
    "explain", "describe", "tell", "please", "give", "mean", "means",
    "difference", "different", "used", "use", "using", "work", "works",
}

# Field weights: an exact keyword hit is the strongest signal, followed by
# the canonical question and topic, then the answer body itself.
FIELD_WEIGHTS = {
    "keywords": 4.0,
    "question": 2.0,
    "topic": 2.5,
    "answer": 0.25,
}

# Below this weighted score the engine admits it does not know.
CONFIDENCE_THRESHOLD = 4.0

_TOKEN_RE = re.compile(r"[a-z0-9]+")

# Phrases that signal the user is following up on the previous answer.
FOLLOWUP_MARKERS = {
    "that", "it", "this", "those", "these", "more", "else", "also",
    "and", "about", "above", "previous", "earlier", "again",
}


def _stem(token):
    """Very small stemmer: fold simple plurals ('antennas' -> 'antenna')."""
    if len(token) > 3 and token.endswith("s") and not token.endswith("ss"):
        return token[:-1]
    return token


def tokenize(text):
    """Split text into normalised content tokens.

    Hyphens and slashes are removed first so compound technical terms stay
    together: 'cross-pol' -> 'crosspol', 'Es/No' -> 'esno', 'Eb/N0' -> 'ebn0',
    'C-band' -> 'cband'.
    """
    cleaned = text.lower().replace("-", "").replace("/", "")
    tokens = []
    for raw in _TOKEN_RE.findall(cleaned):
        token = _stem(raw)
        if token and token not in STOPWORDS:
            tokens.append(token)
    return tokens


def _field_tokens(entry, field):
    if field == "keywords":
        tokens = []
        for keyword in entry["keywords"]:
            tokens.extend(tokenize(keyword))
        return tokens
    return tokenize(entry[field])


# Precompute per-entry token counters and a length normaliser at import time.
_INDEX = []
for _entry in ENTRIES:
    _counters = {field: Counter(_field_tokens(_entry, field)) for field in FIELD_WEIGHTS}
    _length = sum(sum(counter.values()) for counter in _counters.values())
    _INDEX.append({"entry": _entry, "counters": _counters, "length": max(_length, 1)})


def score_entry(query_counts, indexed_entry):
    """TF-style weighted overlap score between the query and one entry."""
    score = 0.0
    for token, query_tf in query_counts.items():
        for field, weight in FIELD_WEIGHTS.items():
            doc_tf = indexed_entry["counters"][field].get(token, 0)
            if doc_tf:
                # Log-scaled document TF so long answers do not dominate.
                score += query_tf * weight * (1.0 + math.log(doc_tf))
    # Mild length normalisation keeps short, focused entries competitive.
    return score / math.sqrt(indexed_entry["length"] / 40.0)


def rank(question, context_entry_id=None):
    """Return all entries scored against the question, best first.

    If ``context_entry_id`` is given (the entry answered in the previous
    turn) and the question looks like a follow-up, the previous entry's
    topic tokens are folded into the query so short follow-ups such as
    'and how is that mitigated?' still resolve sensibly.
    """
    query_counts = Counter(tokenize(question))

    if context_entry_id:
        context = next((i for i in _INDEX if i["entry"]["id"] == context_entry_id), None)
        raw_tokens = set(_TOKEN_RE.findall(question.lower().replace("-", "").replace("/", "")))
        if context is not None and raw_tokens & FOLLOWUP_MARKERS:
            for token in tokenize(context["entry"]["topic"] + " " + context["entry"]["question"]):
                query_counts[token] += 0.5

    scored = [
        (score_entry(query_counts, indexed), indexed["entry"])
        for indexed in _INDEX
    ]
    scored.sort(key=lambda pair: pair[0], reverse=True)
    return scored


def suggested_topics(limit=8):
    """A short list of topics the assistant can answer, for fallback replies."""
    return [entry["topic"] for entry in ENTRIES[:limit]]


def answer_question(question, context_entry_id=None):
    """Answer a question from the knowledge base.

    Returns a dict with the answer text, the matched topic/entry (or None),
    a numeric score and a confidence label ('high' or 'low').
    """
    question = (question or "").strip()
    if not question:
        return {
            "answer": "Please type a question about satellite operations and I will do my best to answer it.",
            "topic": None,
            "entry_id": None,
            "score": 0.0,
            "confidence": "low",
        }

    scored = rank(question, context_entry_id=context_entry_id)
    best_score, best_entry = scored[0]

    if best_score < CONFIDENCE_THRESHOLD:
        topics = ", ".join(suggested_topics())
        return {
            "answer": (
                "I don't have a confident answer for that in my offline knowledge base. "
                "I can answer questions about topics such as: " + topics + ". "
                "Try rephrasing with one of those terms, for example 'What is rain fade?' "
                "or 'How does a link budget work?'"
            ),
            "topic": None,
            "entry_id": None,
            "score": round(best_score, 2),
            "confidence": "low",
        }

    return {
        "answer": best_entry["answer"],
        "topic": best_entry["topic"],
        "entry_id": best_entry["id"],
        "score": round(best_score, 2),
        "confidence": "high",
    }


class ChatSession:
    """A tiny stateful wrapper that remembers the last matched entry so
    follow-up questions can reuse its context."""

    def __init__(self):
        self.last_entry_id = None

    def ask(self, question):
        result = answer_question(question, context_entry_id=self.last_entry_id)
        if result["entry_id"]:
            self.last_entry_id = result["entry_id"]
        return result

    def reset(self):
        self.last_entry_id = None

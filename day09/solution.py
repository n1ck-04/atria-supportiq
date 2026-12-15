import math
from collections import Counter

CORPUS = [
    ("refund my payment please charge", "billing"),
    ("payment failed card charge declined", "billing"),
    ("where is my package shipping delay", "shipping"),
    ("package not delivered shipping late", "shipping"),
]

def tokenize(text):
    """Lowercase, split on non-alphanumeric characters; return list of tokens."""
    tokens, current = [], []
    for ch in text.lower():
        if ch.isalnum():
            current.append(ch)
        elif current:
            tokens.append("".join(current))
            current = []
    if current:
        tokens.append("".join(current))
    return tokens


def tfidf(doc, corpus_texts):
    """Return {term: round(tf*idf, 4)} for terms in doc, terms sorted.
    tf = count/total_tokens; idf = log((1+N)/(1+df)) + 1 over corpus_texts."""
    tokens = tokenize(doc)
    if not tokens:
        return {}
    counts = Counter(tokens)
    total = len(tokens)
    n_docs = len(corpus_texts)
    corpus_sets = [set(tokenize(text)) for text in corpus_texts]
    weights = {}
    for term in sorted(counts):
        df = sum(1 for terms in corpus_sets if term in terms)
        idf = math.log((1 + n_docs) / (1 + df)) + 1
        weights[term] = round((counts[term] / total) * idf, 4)
    return weights


def cosine(a, b):
    """Cosine similarity of two tf-idf dict vectors, round(.,4); 0.0 if either is empty."""
    if not a or not b:
        return 0.0
    dot = sum(weight * b[term] for term, weight in a.items() if term in b)
    norm_a = math.sqrt(sum(w * w for w in a.values()))
    norm_b = math.sqrt(sum(w * w for w in b.values()))
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return round(dot / (norm_a * norm_b), 4)


def classify(doc, labeled_corpus):
    """Nearest-centroid-style: return the label of the corpus text with the highest
    cosine similarity to doc; break ties by the alphabetically smallest label."""
    if not labeled_corpus:
        return None
    corpus_texts = [text for text, _ in labeled_corpus]
    doc_vec = tfidf(doc, corpus_texts)
    scored = [
        (cosine(doc_vec, tfidf(text, corpus_texts)), label)
        for text, label in labeled_corpus
    ]
    best_score = max(score for score, _ in scored)
    return min(label for score, label in scored if score == best_score)

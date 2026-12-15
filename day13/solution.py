
import math

def cosine_similarity(a, b):
    """Cosine similarity of two equal-length vectors, rounded to 2 decimals.
    Returns 0.0 if either vector has zero magnitude."""
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(y * y for y in b))
    if norm_a == 0 or norm_b == 0:
        return 0.0
    dot = sum(x * y for x, y in zip(a, b))
    return round(dot / (norm_a * norm_b), 2)


def top_k_docs(query_vec, docs, k):
    """docs: {doc_id: vector}. Return the k doc_ids most similar to query_vec,
    sorted by similarity descending, ties broken by doc_id ascending."""
    # Ranks on the rounded score, so near-identical matches count as ties.
    ranked = sorted(docs, key=lambda d: (-cosine_similarity(query_vec, docs[d]), d))
    return ranked[:max(k, 0)]

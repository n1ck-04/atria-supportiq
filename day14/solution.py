
def select_chunks(chunks, threshold):
    """Return the doc ids of chunks whose score >= threshold, ranked by score
    descending then doc id ascending. Empty list if none qualify."""
    return [chunk["doc"] for chunk in _qualifying(chunks, threshold)]

def _qualifying(chunks, threshold):
    kept = [chunk for chunk in chunks if chunk["score"] >= threshold]
    return sorted(kept, key=lambda c: (-c["score"], c["doc"]))


def build_answer(chunks, threshold):
    """Assemble a grounded answer with [n] citations, or abstain when the best
    chunk scores below threshold."""
    kept = _qualifying(chunks, threshold)
    if not kept:
        return "ABSTAIN: insufficient evidence"
    return " ".join(f"{chunk['text']} [{n}]" for n, chunk in enumerate(kept, start=1))

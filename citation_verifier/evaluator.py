def verify_citation(claim: str, source_chunk: str) -> dict:
    claim_words = {w.lower() for w in claim.split() if len(w) > 3}
    chunk_lower = source_chunk.lower()
    overlap = [w for w in claim_words if w in chunk_lower]
    score = len(overlap) / max(1, len(claim_words))
    return {"grounded": score >= 0.5, "score": round(score, 2)}

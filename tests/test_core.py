from citation_verifier.evaluator import verify_citation

def test_grounded_claim():
    assert verify_citation("FastAPI supports async endpoints", "FastAPI natively supports async endpoints in Python")["grounded"] is True

def test_ungrounded_claim():
    assert verify_citation("Quantum blockchain compiler", "FastAPI web framework")["grounded"] is False

import sys
import types

from src import search as search_mod


class _Arr:
    def tolist(self): return [[0.0]]


def _fake_modules(distances):
    emb = types.ModuleType("src.embeddings"); emb.embed = lambda texts: _Arr()
    vs = types.ModuleType("src.vectorstore")

    class Col:
        def count(self): return 20
        def query(self, query_embeddings, n_results, include):
            d = distances[:n_results]
            return {"documents": [[f"texte {i}" for i in range(len(d))]],
                    "metadatas": [[{"source_file": f"f{i}.pdf", "page": i + 1} for i in range(len(d))]], "distances": [d]}
    vs.get_collection = lambda: Col()
    return {"src.embeddings": emb, "src.vectorstore": vs}


def _run(distances, k, min_score=0.20):
    saved = {n: sys.modules.get(n) for n in ("src.embeddings", "src.vectorstore")}
    sys.modules.update(_fake_modules(distances))
    try:
        return search_mod.search("question", k, min_score)
    finally:
        for n, m in saved.items():
            if m is None: sys.modules.pop(n, None)
            else: sys.modules[n] = m


def test_keeps_the_k_best_passages_even_if_some_are_weak():
    out = _run([0.30, 0.55, 0.90, 0.95], k=3)          # scores 0.70, 0.45, 0.10, 0.05
    assert len(out) == 3 and [p["score"] for p in out] == [0.7, 0.45, 0.1]


def test_off_topic_question_returns_nothing():
    assert _run([0.90, 0.92, 0.95], k=3) == []          # meilleur score 0.10 < 0.20

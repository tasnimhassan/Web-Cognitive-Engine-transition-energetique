from src import rag


def test_build_messages_numbers_passages_and_strict_prompt():
    passages = [{"source_file": "a.pdf", "page": 3, "text": "Le solaire progresse."},
                {"source_file": "b.html", "page": 1, "text": "L'eolien recule."}]
    msgs = rag.build_messages("Quoi ?", passages)
    assert msgs[0]["role"] == "system" and "uniquement" in msgs[0]["content"]
    user = msgs[1]["content"]
    assert "[1] (source : a.pdf, page 3)" in user and "[2] (source : b.html, page 1)" in user
    assert "QUESTION : Quoi ?" in user


def test_no_passage_means_no_llm_call(monkeypatch):
    monkeypatch.setattr(rag, "search", lambda *a, **k: [])
    monkeypatch.setattr(rag, "_call_ollama", lambda *a, **k: (_ for _ in ()).throw(AssertionError("LLM appele")))
    out = rag.answer("Capitale de l'Australie ?")
    assert out["answer"] == rag.NO_ANSWER and out["sources"] == []
    events = list(rag.stream_answer("Capitale de l'Australie ?"))
    assert [e["type"] for e in events] == ["token", "done"]      # aucune source


def test_stream_emits_error_when_ollama_down(monkeypatch):
    monkeypatch.setattr(rag, "search", lambda *a, **k: [{"source_file": "a.pdf", "page": 1, "text": "x", "score": 0.5}])
    def boom(*a, **k): raise rag.LLMUnavailable("Ollama ne repond pas")
    monkeypatch.setattr(rag, "_call_ollama", boom)
    events = list(rag.stream_answer("q ?"))
    assert events[-1] == {"type": "error", "message": "Ollama ne repond pas"}


PASSAGE = {"source_file": "a.pdf", "page": 1, "text": "Le solaire progresse.", "score": 0.5}


class FakeStream:
    status_code = 200
    def __init__(self, text): self.text = text
    def raise_for_status(self): pass
    def json(self): return {"message": {"content": self.text}}
    def iter_lines(self):
        import json
        for w in self.text.split(" "):
            yield json.dumps({"message": {"content": w + " "}, "done": False}).encode()
        yield json.dumps({"message": {"content": ""}, "done": True}).encode()


def test_is_refusal():
    assert rag.is_refusal("Je ne sais pas : l'information n'est pas dans les documents du corpus.")
    assert rag.is_refusal("je ne sais pas.")
    assert rag.is_refusal("Il n'y a aucune information sur ce sujet dans le contexte.")
    assert rag.is_refusal("")
    assert not rag.is_refusal("La consommation est de 42,3 TWh [1].")
    assert not rag.is_refusal("Le solaire progresse. Je ne sais pas pour le reste [2].")


def test_refusal_hides_sources(monkeypatch):
    monkeypatch.setattr(rag, "search", lambda *a, **k: [PASSAGE])
    monkeypatch.setattr(rag, "_call_ollama", lambda *a, **k: FakeStream("Je ne sais pas : l'information n'est pas dans les documents du corpus."))
    out = rag.answer("Capitale de l'Australie ?")
    assert out["sources"] == [] and out["found"] is False
    events = list(rag.stream_answer("Capitale de l'Australie ?"))
    assert "sources" not in [e["type"] for e in events] and events[-1]["type"] == "done"


def test_real_answer_keeps_sources(monkeypatch):
    monkeypatch.setattr(rag, "search", lambda *a, **k: [PASSAGE])
    monkeypatch.setattr(rag, "_call_ollama", lambda *a, **k: FakeStream("Le solaire progresse [1]."))
    out = rag.answer("Et le solaire ?")
    assert out["found"] is True and len(out["sources"]) == 1 and out["sources"][0]["source_file"] == "a.pdf"
    types = [e["type"] for e in rag.stream_answer("Et le solaire ?")]
    assert types[-2:] == ["sources", "done"] and "token" in types

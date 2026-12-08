"""Pembungkus LLM. Mode nyata memakai API Anthropic; mode MOCK hanya untuk uji alur tanpa kunci."""
import json, re
from . import config

def extract_json(text):
    m = re.search(r"\{.*\}", text, re.S)
    if not m:
        raise ValueError("tidak ada JSON")
    return json.loads(m.group(0))

_client = None
def client():
    global _client
    if _client is None:
        import anthropic
        _client = anthropic.Anthropic(api_key=config.API_KEY)
    return _client

def complete(system, user, tools=None, dispatch=None, max_turns=4, temperature=0.0):
    """Satu panggilan, atau loop alat (function calling) bila tools diberikan. Mengembalikan (teks, daftar_panggilan_alat)."""
    msgs = [{"role": "user", "content": user}]
    calls = []
    for _ in range(max_turns):
        kw = dict(model=config.MODEL, max_tokens=800, temperature=temperature, messages=msgs)
        if system:
            kw["system"] = system
        if tools:
            kw["tools"] = tools
        r = client().messages.create(**kw)
        uses = [b for b in r.content if b.type == "tool_use"]
        if not uses:
            return "".join(b.text for b in r.content if b.type == "text"), calls
        msgs.append({"role": "assistant", "content": r.content})
        results = []
        for u in uses:
            out = dispatch(u.name, u.input)
            calls.append({"name": u.name, "input": u.input, "output": out})
            results.append({"type": "tool_result", "tool_use_id": u.id, "content": json.dumps(out, ensure_ascii=False)})
        msgs.append({"role": "user", "content": results})
    return "{}", calls

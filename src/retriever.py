"""RAG: BM25 sederhana tanpa dependensi, atas data/kb/*.md."""
import math, re
from collections import Counter
from .config import ROOT

STOP = set("yang dan di ke dari untuk saya tidak bisa apa bagaimana dengan atau ini itu ada pada akan sudah".split())

def tok(s):
    return [t for t in re.findall(r"[a-z0-9]+", s.lower()) if t not in STOP]

class Retriever:
    def __init__(self):
        self.docs = {}
        for p in sorted((ROOT / "data" / "kb").glob("KB-*.md")):
            self.docs[p.stem] = p.read_text(encoding="utf-8")
        self.toks = {k: tok(v) for k, v in self.docs.items()}
        self.avg = sum(len(t) for t in self.toks.values()) / len(self.toks)
        self.df = Counter(w for t in self.toks.values() for w in set(t))

    def search(self, query, k=3, min_score=1.0):
        q, n, out = tok(query), len(self.docs), []
        for did, t in self.toks.items():
            c, s = Counter(t), 0.0
            for w in q:
                if w in c:
                    idf = math.log(1 + (n - self.df[w] + .5) / (self.df[w] + .5))
                    s += idf * c[w] * 2.2 / (c[w] + 1.2 * (.25 + .75 * len(t) / self.avg))
            if s >= min_score:
                out.append((did, s))
        out.sort(key=lambda x: -x[1])
        return [(d, self.docs[d]) for d, _ in out[:k]]

from .config import ROOT, PROMPT_VERSION

def load(name, version=None, **vars):
    version = version or PROMPT_VERSION
    path = ROOT / "prompts" / version / f"{name}.md"
    if not path.exists():
        return ""
    text = path.read_text(encoding="utf-8")
    for k, v in vars.items():
        text = text.replace("{{" + k + "}}", str(v))
    return text

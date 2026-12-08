import os, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
try:  # muat .env sederhana bila ada
    for line in (ROOT / ".env").read_text().splitlines():
        if "=" in line and not line.startswith("#"):
            k, v = line.split("=", 1)
            if v.strip():
                os.environ.setdefault(k.strip(), v.strip())
except FileNotFoundError:
    pass
MODEL = os.environ.get("CLAUDE_MODEL", "claude-sonnet-5-5")
PROMPT_VERSION = os.environ.get("PROMPT_VERSION", "v2")
API_KEY = os.environ.get("ANTHROPIC_API_KEY", "")
MOCK = (not API_KEY) or os.environ.get("LLM_MODE") == "mock"
KATEGORI = ["akun_password", "wifi_jaringan", "email", "software_lisensi", "perangkat_keras", "lainnya"]
PRIORITAS = ["rendah", "sedang", "tinggi"]

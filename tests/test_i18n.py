"""EN and SW dictionaries must have identical keys."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def load(lang):
    return json.loads((ROOT / f"src/content/{lang}.json").read_text(encoding="utf-8"))

def test_key_parity():
    en = load("en")
    sw = load("sw")
    only_en = set(en) - set(sw)
    only_sw = set(sw) - set(en)
    assert not only_en, f"missing in SW: {sorted(only_en)}"
    assert not only_sw, f"missing in EN: {sorted(only_sw)}"

def test_no_empty_values():
    for lang in ("en", "sw"):
        for k, v in load(lang).items():
            assert v, f"{lang}.{k} is empty"

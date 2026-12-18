"""生成独立 HTML，不需要第三方包。"""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent


def build(data, template, public):
    def check(record, keys):
        if not all(isinstance(record.get(k), str) and record[k].strip() for k in keys):
            raise ValueError("请补齐字段 " + ", ".join(keys))
        return {k: record[k] for k in keys}

    out = check(data, ["title"])
    cards = [check(c, ["title", "body", "source", "kind"]) for c in data["cards"]]
    if any(c["kind"] not in ("original", "inference") for c in cards):
        raise ValueError("卡片类型无效")
    if not any(c["kind"] == "original" for c in cards):
        raise ValueError("缺少有原文依据的卡片")
    out["cards"] = [c for c in cards if not public or c["kind"] == "original"]
    out["cases"] = [check(c, ["label", "result", "source"]) for c in data["cases"]]
    return template.replace("__LESSON__", json.dumps(out, ensure_ascii=False).replace("<", "\\u003c"))


if __name__ == "__main__":
    data = json.loads((ROOT / "lesson.json").read_text(encoding="utf8"))
    template = (ROOT / "template.html").read_text(encoding="utf8")
    for name in ["study", "share"]:
        (ROOT / (name + ".html")).write_text(build(data, template, name == "share"), encoding="utf8")

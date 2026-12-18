import json
import unittest
from build import build, ROOT


class BuildTests(unittest.TestCase):
    def test_sharing(self):
        data = json.loads((ROOT / "lesson.template.json").read_text(encoding="utf8"))
        data['cards'][0].update(title='A', body='B', source='C')
        data["cards"].append(dict(title="内部内容", kind="inference", source="测试", body="内部推理"))
        data["title"] = "</script>"
        template = (ROOT / "template.html").read_text(encoding="utf8")
        share = build(data, template, True)
        self.assertNotIn("内部推理", share)
        self.assertIn("内部推理", build(data, template, False))
        self.assertIn(r"\u003c/script>", share)
        data["cards"][0]["kind"] = "unknown"
        with self.assertRaises(ValueError):
            build(data, template, True)

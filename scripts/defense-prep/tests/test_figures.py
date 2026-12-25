import json
import re
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import make_figures as mf

REPO = HERE.parents[2]
FOLDER = HERE.parent / "app" / "static" / "figures"
BODY = "Body text that runs across the whole width of the page here"


def line(top, text, left=80, right=510):
    return {"xMin": left, "xMax": right, "yMin": top, "yMax": top + 12, "text": text}


class CutTest(unittest.TestCase):
    def cuts(self, *lines):
        return [(c["number"], c["from"], c["bottom"]) for c in mf.cuts_of({"width": 595, "height": 842, "blocks": [list(lines)]})]

    def test_a_cut_runs_from_the_text_above_to_the_end_of_the_caption(self):
        page = [line(100, BODY), line(114, "its short last line.", right=170), line(200, "a label", 200, 260),
                line(300, "Figure 5.1: Beads. Left to right:"), line(314, "the rest.", right=150), line(360, BODY)]
        self.assertEqual(self.cuts(*page), [("5.1", 126, 326)])

    def test_two_figures_on_a_page_and_a_mention_in_the_text(self):
        page = [line(200, "Figure D.1: One."), line(400, "Figure D.2: Two."), line(500, "Figure D.1 shows " + BODY)]
        self.assertEqual(self.cuts(*page), [("D.1", 0.0, 212), ("D.2", 212, 412)])

    def test_title_is_the_first_sentence(self):
        self.assertEqual(mf.title_of("Figure 3.4: A frame of Figure 5.3. (a) The sensor."), "A frame of Figure 5.3")


class PictureTest(unittest.TestCase):
    def test_every_figure_the_dossier_cites_has_a_picture(self):
        figures = json.loads((FOLDER / "figures.json").read_text(encoding="utf-8"))["figures"]
        for f in figures.values():
            self.assertTrue((FOLDER / f["file"]).is_file(), f["file"])
        cited = set()
        for name in ("questions.md", "concepts.md"):
            text = (REPO / "supporting-material" / "defense" / name).read_text(encoding="utf-8")
            cited |= set(re.findall(r"Figures? ((?:\d|[A-D])\.\d+)", text))
        self.assertGreater(len(cited), 5)
        self.assertEqual(cited - set(figures), set())


if __name__ == "__main__":
    unittest.main()

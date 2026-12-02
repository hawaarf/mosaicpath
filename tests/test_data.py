import math
import unittest
from html.parser import HTMLParser

from catalog import REFERENCE, build_catalogs, records, references, research, sources
from ui.views import CHAPTERS, LEGACY_LINKS, guide_html


class GuideParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.fragments = []
        self.form_count = 0

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if "id" in attributes:
            self.ids.append(attributes["id"])
        if tag == "a" and attributes.get("href", "").startswith("#"):
            self.fragments.append(attributes["href"][1:])
        if tag == "form":
            self.form_count += 1


class ResearchDataTest(unittest.TestCase):
    def test_research_references_match_catalog(self):
        links = sources()
        self.assertEqual(len(links), 47)
        self.assertEqual(set(links), set(references(research())))
        self.assertEqual(dict(REFERENCE.findall(research())), {k: v["url"] for k, v in links.items()})

    def test_metrics_have_valid_sources(self):
        metrics = records("metrics")
        self.assertEqual(len({x["id"] for x in metrics}), 32)
        for row in metrics:
            self.assertTrue(math.isfinite(row["value"]))
            self.assertTrue(row["status"])
            if row["source_id"] is None:
                self.assertEqual(row["status"], "simulation")
            else:
                self.assertIn(row["source_id"], sources())

    def test_generated_catalogs_match_research_and_link_evidence(self):
        for name, data in build_catalogs().items():
            self.assertEqual(data, records(name))
        roles = records("roles")
        self.assertEqual(len({r["role_id"] for r in roles}), len(roles))
        self.assertEqual(len(records("cases")), 7)
        self.assertEqual(len(records("transitions")), 21)
        for entry in roles:
            for sid in entry["evidence_source_ids"]:
                self.assertIn(sid, sources())
        for entry in records("cases"):
            self.assertTrue(entry["source_ids"])
            for sid in entry["source_ids"]:
                self.assertIn(sid, sources())

    def test_guide_links_follow_chapter_order(self):
        parser = GuideParser()
        parser.feed(guide_html())
        chapters = [slug for slug, *_ in CHAPTERS]
        self.assertEqual([slug for slug in parser.ids if slug in chapters], chapters)
        self.assertEqual([slug for slug in parser.fragments[3:] if slug in chapters], chapters)
        self.assertEqual(len(parser.ids), len(set(parser.ids)))
        self.assertLessEqual(set(parser.fragments) | set(LEGACY_LINKS.values()), set(parser.ids))
        self.assertEqual(parser.form_count, 0)


if __name__ == "__main__":
    unittest.main()

import math
import unittest

from catalog import REFERENCE, build_catalogs, records, references, research, sources
from ui.charts import METRICS, figure
from ui.views import match_role


class ResearchDataTest(unittest.TestCase):
    def test_research_references_match_catalog(self):
        links = sources()
        self.assertEqual(len(links), 47)
        self.assertEqual(set(links), set(references(research())))
        self.assertEqual(dict(REFERENCE.findall(research())), {k: v["url"] for k, v in links.items()})

    def test_metrics_have_valid_sources_and_renderable_charts(self):
        metrics = records("metrics")
        self.assertEqual(len({x["id"] for x in metrics}), 32)
        self.assertEqual({x["chart_id"] for x in metrics}, set(METRICS))
        for row in metrics:
            self.assertTrue(math.isfinite(row["value"]))
            self.assertTrue(row["status"])
            if row["source_id"] is None:
                self.assertEqual(row["status"], "simulation")
            else:
                self.assertIn(row["source_id"], sources())
        for name in METRICS:
            rows = [row for row in metrics if row["chart_id"] == name]
            if len({row["unit"] for row in rows}) == 1:
                self.assertTrue(figure(name, rows).to_json())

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
        samples = [r for r in roles if r["title"] == "Content Analyst"]
        self.assertTrue(samples)
        self.assertTrue(match_role(samples[0], "KONTEN"))
        self.assertFalse(match_role(samples[0], "astronot"))


if __name__ == "__main__":
    unittest.main()

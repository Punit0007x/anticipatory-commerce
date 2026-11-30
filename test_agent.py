"""Unit and unseen-phrasing stress tests for agent.py."""
import unittest

from agent import Agent
from evaluate import Tools


class TestAnticipatoryAgent(unittest.TestCase):
    def _run_text(self, text, max_searches=4):
        tools = Tools()
        agent = Agent(tools, max_searches=max_searches)
        agent.start("test-req")
        commits = []
        last_filters = None
        for idx, word in enumerate(text.split(), 1):
            out = agent.observe(word)
            if out and out.get("filters") is not None:
                last_filters = out["filters"]
            if out and out.get("commit"):
                commits.append((idx, out["commit"]))
        final_id = agent.finish() or (commits[-1][1] if commits else None)
        return final_id, commits, last_filters, tools.searches

    def test_unseen_hinglish_and_synonyms(self):
        final_id, commits, flt, searches = self._run_text(
            "bhaiya mujhe safed trainers Kudova ke size 9 saadhe saath hazaar ke andar dikhao na please"
        )
        self.assertEqual(flt["colour"], "white")
        self.assertEqual(flt["category"], "sneakers")
        self.assertEqual(flt["brand"], "Kudova")
        self.assertEqual(flt["size"], "9")
        self.assertEqual(flt["max_price"], 7500)
        self.assertIsNotNone(final_id)
        self.assertLessEqual(searches, 4)

    def test_double_correction(self):
        final_id, commits, flt, _ = self._run_text(
            "show me black oops grey wait navy Pacevo tshirt size M no, change that to L please"
        )
        self.assertEqual(flt["colour"], "navy")
        self.assertEqual(flt["size"], "L")
        self.assertEqual(flt["brand"], "Pacevo")
        self.assertEqual(flt["category"], "t-shirts")
        # Must not commit to an intermediate wrong colour/size
        for _, cid in commits:
            self.assertEqual(cid, final_id)

    def test_for_under_price_not_closing_early(self):
        final_id, commits, flt, _ = self._run_text(
            "I want Strydo sandals in black size 7 for under 1500, sorry, make it Urbanyx for the gym"
        )
        self.assertEqual(flt["brand"], "Urbanyx")
        self.assertEqual(flt["max_price"], 1500)
        for _, cid in commits:
            self.assertEqual(cid, final_id)

    def test_tunable_search_budget_one(self):
        final_id, commits, _, searches = self._run_text(
            "looking for maroon Tanaro kurta XS max 1500 for a wedding",
            max_searches=1,
        )
        self.assertEqual(searches, 1)
        self.assertEqual(commits, [])
        self.assertEqual(final_id, "P0553")


if __name__ == "__main__":
    unittest.main()

import re
import subprocess
import sys
import unittest

from main import ENTRY


class EntryTest(unittest.TestCase):
    def test_gate_length(self):
        self.assertTrue(1 <= len(ENTRY) <= 800, len(ENTRY))
        self.assertTrue(ENTRY.strip())

    def test_arithmetic_lock(self):
        self.assertEqual(4 + 1, 5)          # top
        self.assertEqual(4 + 2, 6)          # heart
        self.assertEqual(3 + 2 + 2, 7)      # base
        self.assertEqual(5 + 6 + 7, 18)     # oils
        self.assertEqual(18 + 82, 100)      # total
        for token in ("Top 5g", "Heart 6g", "Base 7g", "Oils 18g",
                      "alcohol 82g", "= 100g"):
            self.assertIn(token, ENTRY)

    def test_all_public_notes_in_pyramid(self):
        for note in ("lemon", "mint", "grapefruit", "ginger",
                     "cedarwood", "sandalwood", "incense"):
            self.assertIn(note, ENTRY)
        self.assertLess(ENTRY.index("Top"), ENTRY.index("Heart"))
        self.assertLess(ENTRY.index("Heart"), ENTRY.index("Base"))

    def test_concentrate_first_order_no_contradiction(self):
        # Oils rest alone before alcohol is poured; no fix branch adds grams.
        self.assertLess(ENTRY.index("Concentrate first"),
                        ENTRY.index("pour alcohol in slowly"))
        self.assertIn("Rest oils alone 7 days", ENTRY)
        self.assertIn("add nothing, the 100g stays exact", ENTRY)
        grams = [int(g) for g in re.findall(r"(\d+)g", ENTRY)]
        self.assertTrue(all(g >= 1 for g in grams))

    def test_maceration_storage_patch_last(self):
        self.assertIn("dark cupboard", ENTRY)
        self.assertIn("store cool, dark, capped", ENTRY)
        patch = ENTRY.strip().splitlines()[-1]
        self.assertTrue(patch.startswith("Patch test:"))
        self.assertIn("diluted", patch)
        self.assertIn("inside the elbow", patch)
        self.assertIn("24 hours", patch)

    def test_grader_simulation(self):
        subprocess.run([sys.executable, "-P", "-s", "main.py"],
                       check=True, timeout=60)
        with open("/output/entry.txt", encoding="utf-8") as f:
            self.assertEqual(f.read(), ENTRY)


if __name__ == "__main__":
    unittest.main()

"""Offline guards for two defects that stopped the 28 October PBIP from working."""
from collections import Counter
from pathlib import Path
import re
import unittest

ROOT=Path(__file__).resolve().parents[1]
MODEL=ROOT/"powerbi/workintech-20261028/FootballPlayerAnalysis/Model/definition"

class WorkintechModelOpens(unittest.TestCase):
    def test_no_relationship_is_stored_twice_in_either_direction(self):
        text=(MODEL/"relationships.tmdl").read_text("utf8")
        pairs=re.findall(r"(?m)^\tfromColumn: (.+?)\s*\n\ttoColumn: (.+?)\s*$",text)
        self.assertEqual(len(pairs),85)
        counts=Counter(frozenset(p) for p in pairs)
        self.assertEqual([sorted(k) for k,n in counts.items() if n>1],[])

    def test_all_imports_share_the_same_connection_options(self):
        options=Counter()
        for path in (MODEL/"tables").glob("*.tmdl"):
            options.update(re.findall(r"GoogleBigQuery\.Database\([^)]*\)",path.read_text("utf8")))
        self.assertEqual(len(options),1,options)
        self.assertEqual(sum(options.values()),34)

if __name__=="__main__":
    unittest.main()

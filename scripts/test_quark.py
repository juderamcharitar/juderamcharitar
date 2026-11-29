import unittest,xml.etree.ElementTree as ET
from update_quark import *
class TestQuark(unittest.TestCase):
    def test_thresholds(self):
        for i,s in enumerate(CFG['stages'],1):
            self.assertEqual(evolve(s['xp']),i)
            if i>1:self.assertEqual(evolve(s['xp']-1),i-1)
    def test_retention(self):
        s=reconcile({'xp':446},{'2026-11-29':446},[],'now')
        self.assertEqual(s['xp'],446)
        s=reconcile(s,{'2026-11-29':446,'2026-11-30':54},[],'later')
        self.assertEqual((s['xp'],s['stage']),(500,5))
        self.assertEqual(reconcile(s,{'2026-11-30':1},[],'later')['xp'],500)
        self.assertEqual(reconcile(s,{'2026-11-30':54},[],'later')['xp'],500)
    def test_streak(self):
        self.assertEqual(streak({'2026-11-28':1,'2026-11-29':2,'2026-12-01':1}),2)
    def test_render(self):
        for i,s in enumerate(CFG['stages'],1):
            ET.fromstring(svg(i));ET.fromstring(svg(i,s['xp'],{}))
    def test_max(self):
        self.assertEqual(evolve(100000),10)
        self.assertIn('MAXIMUM EVOLUTION',svg(10,100000,{}))
if __name__=='__main__':unittest.main()

import unittest
from routeflow.analytics import summarize
from routeflow.importer import Importer

class ImportTests(unittest.TestCase):
    def test_import(self):
        imp = Importer()
        res = imp.import_lines(["e1,s1,10", "e2,s1,20"])
        self.assertEqual(res.status, "SUCCESS")
        self.assertEqual(summarize(imp.records()), {"count": 2, "total": 30})

    def test_repeat(self):
        imp = Importer()
        imp.import_lines(["e1,s1,10"])
        res = imp.import_lines(["e1,s1,10"])
        self.assertEqual(res.status, "SUCCESS")
        self.assertEqual(summarize(imp.records()), {"count": 1, "total": 10})

    def test_separate_sources(self):
        imp = Importer()
        imp.import_lines(["e1,s1,10", "e1,s2,10"])
        self.assertEqual(summarize(imp.records()), {"count": 2, "total": 20})

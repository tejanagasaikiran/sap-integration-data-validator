import sys,unittest;sys.path.insert(0,"src")
from validator import validate
class T(unittest.TestCase):
 def test(self):self.assertEqual(validate([{"material":"M","plant":"1","currency":"GBP","valid_from":"2026-01-01"}]),[])

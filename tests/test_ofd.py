import pathlib, sys, tempfile, unittest
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/"src"))
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/"examples"))
from docease_toolkit.ofd import parse_ofd, OfdError
from make_sample_ofd import make
class TestOfd(unittest.TestCase):
    def test_sample(self):
        with tempfile.TemporaryDirectory() as d:
            doc=parse_ofd(make(str(pathlib.Path(d)/"s.ofd")))
            self.assertEqual(doc.page_count,1)
            self.assertIn("Hello OFD",doc.text)
            self.assertEqual(doc.pages[0].physical_box,(0.0,0.0,210.0,297.0))
    def test_not_ofd(self):
        with tempfile.TemporaryDirectory() as d:
            p=pathlib.Path(d)/"x.ofd"; p.write_bytes(b"nope")
            with self.assertRaises(OfdError): parse_ofd(p)
if __name__=="__main__": unittest.main()

"""Run: python examples/convert_ofd.py [file.ofd]  (creates sample if omitted)"""
import sys, pathlib, tempfile
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/"src"))
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent))
from docease_toolkit.ofd import parse_ofd
from make_sample_ofd import make
path=sys.argv[1] if len(sys.argv)>1 else make(str(pathlib.Path(tempfile.gettempdir())/"sample.ofd"))
doc=parse_ofd(path)
print(f"file={path} pages={doc.page_count} title={doc.title!r}")
print(doc.text)
assert doc.page_count>=1 and doc.text, "no text extracted"
print("OK")

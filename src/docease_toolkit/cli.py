"""CLI: python -m docease_toolkit.cli info|text file.ofd ; caj in.caj out.pdf"""
import sys
from .ofd import parse_ofd
from .caj import convert_caj_to_pdf

def main(argv=None):
    argv=list(sys.argv[1:] if argv is None else argv)
    if len(argv)>=2 and argv[0] in ("info","text"):
        doc=parse_ofd(argv[1])
        if argv[0]=="info":
            print(f"title={doc.title!r} author={doc.author!r} pages={doc.page_count}")
            for i,p in enumerate(doc.pages,1):
                print(f"page {i}: {p.base_loc} box={p.physical_box} chars={len(p.text)}")
        else:
            print(doc.text)
        return 0
    if len(argv)==3 and argv[0]=="caj":
        print(convert_caj_to_pdf(argv[1],argv[2])); return 0
    print(__doc__); return 2

if __name__=="__main__":
    raise SystemExit(main())

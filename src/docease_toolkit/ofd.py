"""Minimal OFD (GB/T 33190) reader written for this toolkit.

OFD is a ZIP package of XML parts. This module parses OFD.xml ->
DocRoot/Document.xml -> Pages/Page@BaseLoc -> page Content.xml and
extracts TextCode text and page boxes. It does not render layout,
seals or images; for high-fidelity rendering use an OFD renderer
(see THIRD-PARTY.md, e.g. @sharp9/ofdjs, Apache-2.0) or the hosted
service at https://docease.net .
"""
from __future__ import annotations
import posixpath, zipfile
from dataclasses import dataclass, field
from pathlib import Path
from xml.etree import ElementTree as ET

class OfdError(ValueError):
    pass

def _local(tag): return tag.rsplit("}",1)[-1]
def _children(el,name): return [c for c in el if _local(c.tag)==name]
def _find(el,name):
    for c in el.iter():
        if _local(c.tag)==name: return c
    return None
def _text(el,name):
    c=_find(el,name)
    return (c.text or "").strip() if c is not None and c.text else ""

@dataclass
class OfdPage:
    base_loc: str
    physical_box: tuple | None = None
    text: str = ""

@dataclass
class OfdDocument:
    title: str = ""
    author: str = ""
    pages: list = field(default_factory=list)
    @property
    def page_count(self): return len(self.pages)
    @property
    def text(self): return "\n".join(p.text for p in self.pages if p.text)

def _resolve(base_dir, loc):
    loc=loc.replace("\\","/").lstrip("/")
    return posixpath.normpath(posixpath.join(base_dir,loc)) if base_dir else posixpath.normpath(loc)

def parse_ofd(path):
    path=Path(path)
    if not zipfile.is_zipfile(path):
        raise OfdError(f"not an OFD/ZIP package: {path}")
    with zipfile.ZipFile(path) as z:
        names=set(z.namelist())
        if "OFD.xml" not in names:
            raise OfdError("OFD.xml not found; not an OFD package")
        root=ET.fromstring(z.read("OFD.xml"))
        doc_root=_text(root,"DocRoot") or "Doc_0/Document.xml"
        doc_loc=_resolve("",doc_root)
        if doc_loc not in names:
            raise OfdError(f"document part not found: {doc_loc}")
        doc=ET.fromstring(z.read(doc_loc))
        doc_dir=posixpath.dirname(doc_loc)
        out=OfdDocument(title=_text(doc,"Title") or _text(root,"Title"),author=_text(doc,"Author") or _text(root,"Author"))
        pages_el=_find(doc,"Pages")
        if pages_el is None:
            raise OfdError("Document.xml has no Pages element")
        for page_el in _children(pages_el,"Page"):
            loc=page_el.get("BaseLoc") or ""
            page_loc=_resolve(doc_dir,loc)
            page=OfdPage(base_loc=page_loc)
            if page_loc in names:
                pel=ET.fromstring(z.read(page_loc))
                box=_text(pel,"PhysicalBox")
                if box:
                    try: page.physical_box=tuple(float(x) for x in box.split())
                    except ValueError: pass
                lines=[]
                for tc in pel.iter():
                    if _local(tc.tag)=="TextCode" and tc.text and tc.text.strip():
                        lines.append(tc.text.strip())
                page.text="\n".join(lines)
            out.pages.append(page)
        return out

def page_count(path): return parse_ofd(path).page_count
def extract_text(path): return parse_ofd(path).text

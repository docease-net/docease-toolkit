"""DocEase OFD/CAJ toolkit (own wrapper code, AGPL-3.0-only)."""
from .ofd import OfdDocument, OfdError, extract_text, page_count
from .caj import CajError, convert_caj_to_pdf
__all__=["OfdDocument","OfdError","extract_text","page_count","CajError","convert_caj_to_pdf"]
__version__="0.1.0"

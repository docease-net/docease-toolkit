"""CAJ/KDH/HN/C8 -> PDF wrapper.

The conversion engine is NOT vendored in this repository. It is the
third-party MIT-licensed rwv/caj2pdf-rust project
(https://github.com/rwv/caj2pdf-rust). Install its CLI separately
(GitHub Releases, or `cargo install caj2pdf` if published for your
platform) and this wrapper invokes it as a separate process.
No CNKI font pack is bundled; see THIRD-PARTY.md.
"""
from __future__ import annotations
import shutil, subprocess
from pathlib import Path

class CajError(RuntimeError):
    pass

def convert_caj_to_pdf(src, dst, *, executable="caj2pdf", timeout=300):
    src, dst = Path(src), Path(dst)
    if not src.is_file():
        raise CajError(f"input not found: {src}")
    exe=shutil.which(executable)
    if exe is None:
        raise CajError(
            "caj2pdf CLI not found. Install the MIT-licensed "
            "rwv/caj2pdf-rust engine separately: "
            "https://github.com/rwv/caj2pdf-rust/releases "
            "(this toolkit does not vendor it), or use https://docease.net"
        )
    proc=subprocess.run([exe,str(src),"-o",str(dst)],
                        capture_output=True,text=True,timeout=timeout)
    if proc.returncode!=0 or not dst.is_file():
        raise CajError(f"caj2pdf failed ({proc.returncode}): {proc.stderr.strip()[:500]}")
    return dst

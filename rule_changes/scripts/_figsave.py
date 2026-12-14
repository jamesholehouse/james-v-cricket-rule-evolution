"""_figsave.py - import for its side effect: every Figure.savefig('x.png') also writes a vector 'x.pdf' and the PNG is saved at >= 300 dpi.
Used by the figure scripts (10, 11, 12, 13, 19) so that figures are publication quality."""
from pathlib import Path

import matplotlib.figure as _mf

_orig = _mf.Figure.savefig


def _savefig(self, fname, *args, **kwargs):
    if isinstance(fname, (str, Path)) and str(fname).lower().endswith(".png"):
        pdf_kwargs = {k: v for k, v in kwargs.items() if k != "dpi"}
        _orig(self, str(fname)[:-4] + ".pdf", *args, **pdf_kwargs)
        kwargs["dpi"] = max(kwargs.get("dpi") or 0, 300)
    return _orig(self, fname, *args, **kwargs)


_mf.Figure.savefig = _savefig

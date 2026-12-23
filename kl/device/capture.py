# Compatibility shim for the old kl.device.capture module.
from kl.device.capture_methods import *


def __getattr__(name):
    if name == "render_full":
        from kl.device.capture_methods import bitblt
        return bitblt.render_full
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")

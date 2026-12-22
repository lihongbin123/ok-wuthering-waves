"""FP16 WGC capture with fixed HDR-to-SDR exposure conversion."""
from kl.device.capture_methods.windows_graphics import WindowsGraphicsCaptureMethod


class WindowsGraphicsCaptureHDRMethod(WindowsGraphicsCaptureMethod):
    name = "Windows Graphics Capture HDR"
    description = "Only use when using Windows AutoHDR (Not Recommended)"
    hdr = True

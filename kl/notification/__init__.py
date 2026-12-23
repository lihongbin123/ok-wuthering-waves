from kl.notification.manager import NotificationManager
from kl.notification.tray import TraySystemNotifier
from kl.util.os_support import IS_WINDOWS

__all__ = ['NotificationManager', 'TraySystemNotifier']

if IS_WINDOWS:
    from kl.notification.system import WindowsSystemNotifier
    __all__.append('WindowsSystemNotifier')

import objc
import Quartz


def send_to_desktop(widget):
    view = objc.objc_object(c_void_p=int(widget.winId()))
    window = view.window()

    icons = Quartz.CGWindowLevelForKey(Quartz.kCGDesktopIconWindowLevelKey)
    window.setLevel_(icons + 1)


def someone_is_here():
    """False while the screen is asleep or locked.

    A sleeping Mac wakes itself for a moment now and then, with the screen off.
    Without this check, the elephant would think you had come back.
    """
    if Quartz.CGDisplayIsAsleep(Quartz.CGMainDisplayID()):
        return False
    session = Quartz.CGSessionCopyCurrentDictionary() or {}
    return not session.get("CGSSessionScreenIsLocked", False)

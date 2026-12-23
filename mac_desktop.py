import AppKit
import objc
import Quartz

FRONT = AppKit.NSFloatingWindowLevel
DESKTOP = Quartz.CGWindowLevelForKey(Quartz.kCGDesktopIconWindowLevelKey) + 1

EVERY_DESKTOP = AppKit.NSWindowCollectionBehaviorCanJoinAllSpaces
OVER_FULL_SCREEN = AppKit.NSWindowCollectionBehaviorFullScreenAuxiliary


def mac_window(widget):
    """Find the macOS window behind one of our widgets."""
    return objc.objc_object(c_void_p=int(widget.winId())).window()


def send_to_desktop(widget):
    """Just above the desktop icons, and behind every normal window."""
    window = mac_window(widget)
    window.setCollectionBehavior_(EVERY_DESKTOP)
    window.setLevel_(DESKTOP)


def bring_to_front(widget):
    """In front of everything, without interrupting your typing."""
    window = mac_window(widget)
    window.setCollectionBehavior_(EVERY_DESKTOP | OVER_FULL_SCREEN)
    window.setLevel_(FRONT)
    window.orderFrontRegardless()


def invite_typing(widget):
    """Bring an ordinary window forward, ready for you to type in."""
    app = AppKit.NSApplication.sharedApplication()
    app.activateIgnoringOtherApps_(True)
    mac_window(widget).makeKeyAndOrderFront_(None)


def show_quietly(widget):
    """On top of your ordinary windows once, without interrupting your typing."""
    mac_window(widget).orderFrontRegardless()


def app_in_use():
    """The app whose menus are at the top of the screen. That is never the elephant."""
    return AppKit.NSWorkspace.sharedWorkspace().menuBarOwningApplication()


def give_back_focus(app):
    """Opening the elephant makes it the active app. Hand that back to yours."""
    if app is not None and AppKit.NSApplication.sharedApplication().isActive():
        app.activateWithOptions_(0)


def hide_dock_icon():
    """The Dock only needs one elephant: the 'Find my elephant' icon."""
    app = AppKit.NSApplication.sharedApplication()
    app.setActivationPolicy_(AppKit.NSApplicationActivationPolicyAccessory)


def someone_is_here():
    """False while the screen is asleep or locked.

    A sleeping Mac wakes itself for a moment now and then, with the screen off.
    Without this check, the elephant would think you had come back.
    """
    if Quartz.CGDisplayIsAsleep(Quartz.CGMainDisplayID()):
        return False
    session = Quartz.CGSessionCopyCurrentDictionary() or {}
    return not session.get("CGSSessionScreenIsLocked", False)

import objc
import Quartz


def send_to_desktop(widget):
    view = objc.objc_object(c_void_p=int(widget.winId()))
    window = view.window()

    icons = Quartz.CGWindowLevelForKey(Quartz.kCGDesktopIconWindowLevelKey)
    window.setLevel_(icons + 1)

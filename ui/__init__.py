from . import icons as icons
from . import info_panel, tabs

modules = (tabs, info_panel)


def register() -> None:
    for mod in modules:
        if hasattr(mod, "register"):
            mod.register()


def unregister() -> None:
    for mod in reversed(modules):
        if hasattr(mod, "unregister"):
            mod.unregister()

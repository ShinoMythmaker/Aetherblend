from . import features, preferences, ui
from .utils import addon_dependencies


def register() -> None:
    addon_dependencies.print_missing_required_addons()
    ui.icons.register()
    preferences.register()
    features.register()
    ui.register()


def unregister() -> None:
    ui.unregister()
    features.unregister()
    preferences.unregister()
    ui.icons.unregister()

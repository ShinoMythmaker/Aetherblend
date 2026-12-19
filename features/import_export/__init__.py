from . import export_anim, export_pose, import_character, panels, file_handler

## this should be reconsidered since technicly these files are self contained and dont need exposure
## beyond register
__all__ = ["export_anim", "export_pose", "import_character", "panels"]

modules = (import_character, export_anim, export_pose, panels, file_handler)


def register() -> None:
    for mod in modules:
        mod.register()


def unregister() -> None:
    for mod in reversed(modules):
        mod.unregister()

from . import operators, panels, properties

__all__ = ["operators", "panels", "properties"]

modules = (properties, operators, panels)


def register() -> None:
    for mod in modules:
        mod.register()


def unregister() -> None:
    for mod in reversed(modules):
        mod.unregister()

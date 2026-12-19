import bpy
from bpy.props import EnumProperty

TAB_ITEMS = [
    ("IMPORT_EXPORT", "Import/Export", "Import and Export tools", "IMPORT", 0),
    ("CPLUS", "C+", "Customize Plus tools", "MODIFIER", 1),
    ("GENERATE", "Generate", "Rig generation tools", "ARMATURE_DATA", 2),
    ("RIG_LAYERS", "Rig Layers", "Rig layers", "BONE_DATA", 3),
    ("RIG_UI", "Rig UI", "Rig UI and bake settings", "PROPERTIES", 4),
]

ACTIVE_TAB_PROP_NAME = "active_tab"
DEFAULT_TAB = "IMPORT_EXPORT"


def get_active_tab(context: bpy.types.Context) -> str:
    tabs = getattr(getattr(context, "scene", None), "aether_tabs", None)
    if tabs is None:
        return DEFAULT_TAB
    return getattr(tabs, ACTIVE_TAB_PROP_NAME, DEFAULT_TAB)


def set_active_tab(context: bpy.types.Context, value: str) -> None:
    tabs = getattr(getattr(context, "scene", None), "aether_tabs", None)
    if tabs is None:
        return
    setattr(tabs, ACTIVE_TAB_PROP_NAME, value)


class AETHER_PG_ui_tabs(bpy.types.PropertyGroup):
    active_tab: EnumProperty(
        name="Active Tab",
        description="Currently active tab in AetherBlend panel",
        items=TAB_ITEMS,
        default=DEFAULT_TAB,
    )  # type: ignore


def register() -> None:
    bpy.utils.register_class(AETHER_PG_ui_tabs)
    bpy.types.Scene.aether_tabs = bpy.props.PointerProperty(type=AETHER_PG_ui_tabs)


def unregister() -> None:
    del bpy.types.Scene.aether_tabs
    bpy.utils.unregister_class(AETHER_PG_ui_tabs)

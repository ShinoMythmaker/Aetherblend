import bpy

from ..preferences import visible_in_current_area
from .tabs import ACTIVE_TAB_PROP_NAME

GITHUB_URL = "https://github.com/ShinoMythmaker/Aetherblend"


class AETHER_PT_ui_info(bpy.types.Panel):
    bl_label = " "
    bl_idname = "AETHER_PT_ui_info"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "AetherBlend"
    bl_order = 0

    @classmethod
    def poll(cls, context: bpy.types.Context) -> bool:
        return visible_in_current_area(context)

    def draw_header(self, context: bpy.types.Context) -> None:
        self.layout.label(text="AetherBlend")

    def draw(self, context: bpy.types.Context) -> None:
        layout = self.layout

        layout.operator("wm.url_open", text="Support & Links", icon="HEART").url = "https://www.patreon.com/ShinoMythmaker"

        row = layout.row()
        row.operator("wm.url_open", text="Wiki", icon="HELP").url = "https://aetherblend.mythmaker-studio.com/index.html"
        row.operator("wm.url_open", text="Issues", icon="BOOKMARKS").url = f"{GITHUB_URL}/issues"

        # Tab selector
        layout.separator()
        tabs = context.scene.aether_tabs

        # Check if armature is selected
        armature = context.active_object
        has_armature = armature is not None and armature.type == "ARMATURE"

        # Check if armature has rig_id (for Rig Layers tab)
        has_rig_id = False
        if has_armature:
            rig_id = armature.data.get("rig_id")
            has_rig_id = rig_id is not None

        split = layout.split(factor=0.2, align=True)
        split.prop_enum(tabs, ACTIVE_TAB_PROP_NAME, "IMPORT_EXPORT", icon="FILE", text="")
        split = split.split(factor=0.25, align=True)
        col = split.column(align=True)
        col.enabled = has_armature
        col.prop_enum(tabs, ACTIVE_TAB_PROP_NAME, "CPLUS", icon="MODIFIER", text="")
        split = split.split(factor=0.333, align=True)
        col = split.column(align=True)
        col.enabled = has_armature
        col.prop_enum(tabs, ACTIVE_TAB_PROP_NAME, "GENERATE", icon="POSE_HLT", text="")
        split = split.split(factor=0.5, align=True)
        col = split.column(align=True)
        col.enabled = has_rig_id
        col.prop_enum(tabs, ACTIVE_TAB_PROP_NAME, "RIG_LAYERS", icon="BONE_DATA", text="")
        col = split.column(align=True)
        col.enabled = has_rig_id
        col.prop_enum(tabs, ACTIVE_TAB_PROP_NAME, "RIG_UI", icon="PROPERTIES", text="")


def register() -> None:
    bpy.utils.register_class(AETHER_PT_ui_info)


def unregister() -> None:
    bpy.utils.unregister_class(AETHER_PT_ui_info)

import bpy


class AETHER_PROP_CustomizePlus(bpy.types.PropertyGroup):
    """Store Customize+ data and backup settings on armatures."""

    code: bpy.props.StringProperty(name="C+ String", description="Paste your Customize+ string here")  # type: ignore
    applied: bpy.props.BoolProperty(name="C+ Applied", description="Tracks if C+ is currently applied to this armature", default=False)  # type: ignore
    backup_armature: bpy.props.PointerProperty(
        name="Backup Armature",
        type=bpy.types.Object,
        description="Reference to the backup armature for C+ reversion",
        poll=lambda self, obj: obj.type == "ARMATURE",
    )  # type: ignore


def register() -> None:
    bpy.utils.register_class(AETHER_PROP_CustomizePlus)
    bpy.types.Object.aether_cplus = bpy.props.PointerProperty(type=AETHER_PROP_CustomizePlus)


def unregister() -> None:
    if hasattr(bpy.types.Object, "aether_cplus"):
        del bpy.types.Object.aether_cplus
    bpy.utils.unregister_class(AETHER_PROP_CustomizePlus)

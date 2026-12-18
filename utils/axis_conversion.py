import bpy
from bpy_extras.io_utils import axis_conversion as _bpy_axis_conversion
from mathutils import Matrix

DEFAULT_PRIMARY_BONE_AXIS = "X"
DEFAULT_SECONDARY_BONE_AXIS = "Y"

# ---------------------------------------------------------------------------
# Matrix helpers
# ---------------------------------------------------------------------------


def get_import_correction_matrix(primary_axis: str, secondary_axis: str) -> Matrix:
    """Return the 4×4 bone-correction matrix for import."""
    if (primary_axis, secondary_axis) == ("Y", "X"):
        return Matrix.Identity(4)
    return _bpy_axis_conversion(
        from_up="Y",
        from_forward="X",
        to_up=primary_axis,
        to_forward=secondary_axis,
    ).to_4x4()


def get_export_correction_matrix(primary_axis: str, secondary_axis: str) -> Matrix:
    """Return the 4×4 bone-correction matrix for export."""
    if (primary_axis, secondary_axis) == ("Y", "X"):
        return Matrix.Identity(4)
    return _bpy_axis_conversion(
        from_up=primary_axis,
        from_forward=secondary_axis,
        to_up="Y",
        to_forward="X",
    ).to_4x4()


# ---------------------------------------------------------------------------
# Armature bone-axis helpers
# ---------------------------------------------------------------------------


def apply_bone_axis_to_armature(
    armature: bpy.types.Object,
    primary_axis: str,
    secondary_axis: str,
) -> None:
    """Apply primary and secondary bone axis orientation to an armature."""
    if not armature or armature.type != "ARMATURE":
        return
    if (primary_axis, secondary_axis) == ("Y", "X"):
        return

    correction = get_import_correction_matrix(primary_axis, secondary_axis)
    previous_mode = armature.mode

    bpy.context.view_layer.objects.active = armature
    bpy.ops.object.mode_set(mode="EDIT")
    try:
        for bone in armature.data.edit_bones:
            bone.matrix = bone.matrix @ correction
    finally:
        bpy.ops.object.mode_set(mode=previous_mode)


def revert_bone_axis_on_armature(
    armature: bpy.types.Object,
    primary_axis: str,
    secondary_axis: str,
) -> None:
    """Revert primary and secondary bone axis orientation on an armature."""
    if not armature or armature.type != "ARMATURE":
        return
    if (primary_axis, secondary_axis) == ("Y", "X"):
        return

    correction = get_import_correction_matrix(primary_axis, secondary_axis)
    previous_mode = armature.mode
    bpy.context.view_layer.objects.active = armature
    bpy.ops.object.mode_set(mode="EDIT")
    try:
        for bone in armature.data.edit_bones:
            bone.matrix = bone.matrix @ correction.inverted()
    finally:
        bpy.ops.object.mode_set(mode=previous_mode)

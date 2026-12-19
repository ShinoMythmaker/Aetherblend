import bpy

from .... import definitions
from . import _female, _male


class Module(definitions.RigModule):
    """Build only the selected anatomy when IVCS is enabled."""

    name = "FFXIV Player Genitals"

    def __init__(self) -> None:
        self.parts: list[definitions.RigModule] = []

    # ------------------------------------------------------------------------

    def meta_edit(self, rig: bpy.types.Object) -> None:
        self.parts = []
        if self.toggles is None:
            raise ValueError(f"{self.name} requires template toggles")
        if self.toggles.ivcs == "OFF":
            return
        sex = self.toggles.sex
        if sex == "OFF":
            return
        if sex not in {"FEMALE", "MALE"}:
            raise ValueError(f"Unknown sex mode: {sex}")
        if sex == "FEMALE":
            self.parts.append(_female.Module())
        if sex == "MALE":
            self.parts.append(_male.Module())
        for part in self.parts:
            part.toggles = self.toggles
            part.meta_edit(rig)

    # ------------------------------------------------------------------------

    def meta_pose(self, rig: bpy.types.Object) -> None:
        for part in self.parts:
            part.meta_pose(rig)

    # ------------------------------------------------------------------------

    def final_edit(self, rig: bpy.types.Object) -> None:
        for part in self.parts:
            part.final_edit(rig)

    # ------------------------------------------------------------------------

    def final_pose(self, rig: bpy.types.Object) -> None:
        for part in self.parts:
            part.final_pose(rig)

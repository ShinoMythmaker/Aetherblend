import bpy

from .... import definitions
from .... import instructions as abi


class Module(definitions.RigModule):
    name = "FFXIV Player General"

    def final_pose(self, rig: bpy.types.Object) -> None:
        abi.widget(rig, "root",widget_name="AB_WGT_logo_ffxiv")

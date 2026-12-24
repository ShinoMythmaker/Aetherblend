import os
from shlex import split

import bpy
from bpy.props import BoolProperty, StringProperty

from ... import utils
from ...preferences import get_preferences
from ...ui.tabs import set_active_tab
from ...utils import addon_dependencies
from ...utils.axis_conversion import DEFAULT_PRIMARY_BONE_AXIS, DEFAULT_SECONDARY_BONE_AXIS


class AETHER_OT_import_export_import_character(bpy.types.Operator):
    bl_idname = "aether.import_export_import_character"
    bl_label = "Import Character"
    bl_description = "Import a character model into Blender with various options"
    bl_options = {"REGISTER", "UNDO"}

    filepath: StringProperty(subtype="FILE_PATH")  # type: ignore
    filter_glob: StringProperty(default="*.gltf;*.glb;*.fbx;*.zip;*.meddle", options={"HIDDEN"})  # type: ignore

    s_pack_images: BoolProperty(name="Pack-Images", description="Pack all Images into .blend file", default=True)  # type: ignore
    s_merge_vertices: BoolProperty(
        name="Merge Vertices",
        description="The glTF format requires discontinuous normals, UVs, and other vertex attributes to be stored as separate vertices, as required for rendering on typical graphics hardware. This option attempts to combine co -located vertices where possible. Currently cannot combine verts with different normals.",  # noqa: E501
        default=False,
    )  # type: ignore
    s_import_collection: BoolProperty(name="Import-Collection", description="Stores all import in a seperatre Collection", default=True)  # type: ignore

    s_merge_skin: BoolProperty(name="Merge Skin", description="Merges all skin objects", default=True)  # type: ignore
    s_merge_by_material: BoolProperty(name="Merge by Material", description="Merges all objects with the same material", default=True)  # type: ignore

    s_import_with_meddle_shaders: BoolProperty(
        name="Use Meddle Shaders",
        description="Applies Meddle Shaders to equipment and character features using the Meddle shader cache",
        default=True,
    )  # type: ignore
    s_import_ab_iris_shader: BoolProperty(
        name="AB Iris Shader",
        description="Apply the built-in AetherBlend Iris shader setup after Meddle shader import",
        default=True,
    )  # type: ignore
    s_import_ab_limbal_shader: BoolProperty(
        name="AB Limbal Shader",
        description="Apply the built-in AetherBlend Limbal shader setup after Meddle shader import",
        default=True,
    )  # type: ignore
    s_import_with_ffgear_shaders: BoolProperty(
        name="Use FFGear Shaders",
        description="Applies FFGear Shaders to equipment using the Meddle shader cache",
        default=True,
    )  # type: ignore

    s_disable_bone_shape: BoolProperty(
        name="Disable Bone Shapes", description="Disables the generation of Bone Shapes on Import", default=True
    )  # type: ignore
    s_apply_pose_track: BoolProperty(
        name="Apply Pose Track", description="Applies the pose track to the rest pose on Import", default=False
    )  # type: ignore
    s_create_backup_armature: BoolProperty(
        name="Create Backup Armature",
        description="Create a backup armature for C+ reversion after import",
        default=True,
    )  # type: ignore
    s_disable_axis_conversion: BoolProperty(
        name="Disable Axis Conversion",
        description="Disables the automatic axis conversion on import",
        default=False,
    )  # type: ignore

    s_post_op_search_cplus: BoolProperty(
        name="Search C-Plus",
        description="Search and populate C+ if found",
        default=True,
    )  # type: ignore
    
    s_post_op_cplus: BoolProperty(
        name="C-Plus",
        description="Apply C+ automaticly (Requires \"Search C-Plus\" to be enabled)",
        default=False,
    )  # type: ignore

    s_post_op_generate_rig: BoolProperty(
        name="Generate Rig",
        description="Automatically generate a rig for the imported character, this will use default settings.",
        default=False,
    )  # type: ignore

    def invoke(self, context: bpy.types.Context, event: bpy.types.Event) -> set[str]:
        prefs = get_preferences()
        if prefs.default_meddle_import_path:
            self.filepath = prefs.default_meddle_import_path

        if not addon_dependencies.is_addon_enabled(module_name="meddle", display_name="Meddle Tools"):
            self.s_import_with_meddle_shaders = False
            self.s_import_ab_iris_shader = False
            self.s_import_ab_limbal_shader = False
        if not addon_dependencies.is_addon_enabled(module_name="ffgear", display_name="FFGear"):
            self.s_import_with_ffgear_shaders = False

        context.window_manager.fileselect_add(self)
        return {"RUNNING_MODAL"}

    def draw(self, context: bpy.types.Context) -> None:
        indent = 0.3
        indent_nested = 0.3
        layout = self.layout

        # Import Settings Title
        layout.label(text="Import Settings", icon="PREFERENCES")

        # Import Options Section
        box = layout.box()
        row = box.row()
        row.label(text="GLTF Import", icon="IMPORT")

        col = box.column(align=True)

        split = col.split(factor=indent)
        split.label(text=" ")
        split.prop(self, "s_pack_images")

        split = col.split(factor=indent)
        split.label(text=" ")
        split.prop(self, "s_merge_vertices")

        split = col.split(factor=indent)
        split.label(text=" ")
        split.prop(self, "s_import_collection")

        # Mesh Options Section
        box = layout.box()
        row = box.row()
        row.label(text="Mesh Options", icon="MESH_DATA")

        col = box.column(align=True)

        split = col.split(factor=indent)
        split.label(text=" ")
        split.prop(self, "s_merge_skin")

        split = col.split(factor=indent)
        split.label(text=" ")
        split.prop(self, "s_merge_by_material")

        # Shaders Section
        box = layout.box()
        row = box.row()
        row.label(text="Shaders", icon="SHADING_RENDERED")

        has_meddle = addon_dependencies.is_addon_enabled(module_name="meddle", display_name="Meddle Tools")
        has_ffgear = addon_dependencies.is_addon_enabled(module_name="ffgear", display_name="FFGear")

        col = box.column(align=True)
        split = col.split(factor=indent)
        left = split.row(align=True)
        left.alignment = "RIGHT"
        left.label(text="", icon="BLANK1" if has_meddle else "ERROR")

        meddle_toggle = split.row(align=True)
        meddle_toggle.enabled = has_meddle
        meddle_toggle.prop(self, "s_import_with_meddle_shaders")

        split = col.split(factor=indent_nested)
        split.label(text=" ")
        iris_toggle = split.row(align=True)
        iris_toggle.enabled = has_meddle and self.s_import_with_meddle_shaders
        iris_toggle.prop(self, "s_import_ab_iris_shader")

        split = col.split(factor=indent_nested)
        split.label(text=" ")
        limbal_toggle = split.row(align=True)
        limbal_toggle.enabled = has_meddle and self.s_import_with_meddle_shaders
        limbal_toggle.prop(self, "s_import_ab_limbal_shader")

        split = col.split(factor=indent)
        left = split.row(align=True)
        left.alignment = "RIGHT"
        left.label(text="", icon="BLANK1" if has_ffgear else "ERROR")

        ffgear_toggle = split.row(align=True)
        ffgear_toggle.enabled = has_ffgear
        ffgear_toggle.prop(self, "s_import_with_ffgear_shaders")

        # Armature Section
        box = layout.box()
        row = box.row()
        row.label(text="Armature", icon="ARMATURE_DATA")

        col = box.column(align=True)
        split = col.split(factor=indent)
        split.label(text=" ")
        split.prop(self, "s_disable_bone_shape")

        split = col.split(factor=indent)
        split.label(text=" ")
        split.prop(self, "s_apply_pose_track")

        split = col.split(factor=indent)
        split.label(text=" ")
        split.prop(self, "s_create_backup_armature")

        split = col.split(factor=indent)
        split.label(text=" ")
        split.prop(self, "s_disable_axis_conversion")

        # Armature Section
        box = layout.box()
        row = box.row()
        row.label(text="Post Import", icon="IMPORT")
        
        col = box.column(align=True)
        split = col.split(factor=indent)
        split.label(text=" ")
        split.prop(self, "s_post_op_search_cplus")

        split = col.split(factor=indent)
        split.label(text=" ")
        cplus_chckbx = split.row(align=True)
        cplus_chckbx.enabled = self.s_post_op_search_cplus
        cplus_chckbx.prop(self, "s_post_op_cplus")

        split = col.split(factor=indent)
        split.label(text=" ")
        split.prop(self, "s_post_op_generate_rig")
        

    def execute(self, context: bpy.types.Context) -> set[str]:
        bpy.context.window.cursor_set("WAIT")

        if not self.filepath or not (
            self.filepath.lower().endswith(".gltf") or self.filepath.lower().endswith(".glb") or self.filepath.lower().endswith(".fbx") or self.filepath.lower().endswith(".zip") or self.filepath.lower().endswith(".meddle")
        ):
            self.report({"ERROR"}, "[AetherBlend] Invalid file format. Please select a .gltf, .glb, .fbx, .zip, .meddle file.")
            return {"CANCELLED"}

        # Check if the file is a zip or meddle archive
        is_zip = self.filepath.endswith(".zip") or self.filepath.endswith(".meddle")
        temp_dir = None

        if is_zip:
            try:
                archive, temp_dir = utils.import_export.extract_archive(self.filepath)
                if not archive:
                    self.report({"ERROR"}, "[AetherBlend] Failed to extract archive.")
                    return {"CANCELLED"}
                model_paths = utils.import_export.search_for_files(archive, (".gltf", ".glb", ".fbx"))
                if not model_paths:
                    self.report({"ERROR"}, "[AetherBlend] No model files found in the archive.")
                    return {"CANCELLED"}
                self.filepath = model_paths[0]
            except Exception as e:
                self.report({"ERROR"}, f"[AetherBlend] Failed to import archive: {e}")
                return {"CANCELLED"}

        if context.screen:
            for area in context.screen.areas:
                for space in area.spaces:
                    if space.type == "VIEW_3D":
                        space.show_object_viewport_armature = True

        # Import the model
        imported_objects = utils.import_export.import_model(
            self.filepath, self.s_pack_images, self.s_disable_bone_shape, self.s_merge_vertices
        )

        # Process the imported objects with settings in mind
        if self.s_import_collection:
            import_collection = utils.collection.create_collection("Model_Import")
            import_collection.color_tag = "COLOR_05"
            utils.collection.link_to_collection(imported_objects, import_collection)

        if self.s_merge_by_material:
            imported_objects = utils.object.merge_by_material(imported_objects)

        if self.s_merge_skin:
            imported_objects = utils.object.merge_by_name(imported_objects, "skin")

        meddle_shader_ok = False
        if self.s_import_with_meddle_shaders:
            try:
                ok = utils.object.import_meddle_shader(self.filepath, imported_objects)
                meddle_shader_ok = bool(ok)
                if not ok:
                    self.report({"WARNING"}, "[AetherBlend] Meddle shader import skipped or failed; keeping default shaders")
            except Exception as e:
                self.report({"ERROR"}, f"[AetherBlend] Failed to import Meddle shaders. Applying default shaders instead: {e}")
        if self.s_import_with_ffgear_shaders:
            try:
                ok = utils.object.import_ffgear_shader(self.filepath, imported_objects)
                if not ok:
                    self.report({"WARNING"}, "[AetherBlend] FFGear shader import skipped or failed; keeping default shaders")
            except Exception as e:
                self.report({"ERROR"}, f"[AetherBlend] Failed to import FFGear Shaders. Applying default shaders instead: {e}")

        bpy.ops.object.select_all(action="DESELECT")

        armature = utils.armature.find_armature_in_objects(imported_objects)
        if armature:
            # First apply pose track to rest pose.
            if self.s_apply_pose_track:
                apply_pose_to_rest_pose(armature)

            clear_animation_data(armature)
            utils.armature.reset_pose_bones(armature)

            if not self.s_disable_axis_conversion:
                utils.axis_conversion.apply_bone_axis_to_armature(armature, DEFAULT_PRIMARY_BONE_AXIS, DEFAULT_SECONDARY_BONE_AXIS)

            bpy.context.view_layer.objects.active = armature
            bpy.ops.object.mode_set(mode="EDIT")
            bpy.ops.armature.select_all(action="SELECT")
            bpy.ops.armature.assign_to_collection(new_collection_name="Original")
            bpy.ops.object.mode_set(mode="OBJECT")

            utils.object.select_single(armature)

            if self.s_create_backup_armature:
                try:
                    result = bpy.ops.aether.create_backup_armature("EXEC_DEFAULT")
                    if "FINISHED" not in result:
                        self.report({"WARNING"}, "[AetherBlend] Character imported, but C+ backup creation did not finish")
                except RuntimeError as exc:
                    self.report({"WARNING"}, f"[AetherBlend] Character imported, but C+ backup creation failed: {exc}")

            if meddle_shader_ok and self.s_import_ab_iris_shader:
                try:
                    result = bpy.ops.aether.shaders_iris("EXEC_DEFAULT")
                    if "FINISHED" not in result:
                        self.report({"WARNING"}, "[AetherBlend] AB Iris shader setup did not finish")
                except Exception as e:
                    self.report({"WARNING"}, f"[AetherBlend] AB Iris shader setup failed: {e}")

            if meddle_shader_ok and self.s_import_ab_limbal_shader:
                try:
                    result = bpy.ops.aether.shaders_limbal("EXEC_DEFAULT")
                    if "FINISHED" not in result:
                        self.report({"WARNING"}, "[AetherBlend] AB Limbal shader setup did not finish")
                except Exception as e:
                    self.report({"WARNING"}, f"[AetherBlend] AB Limbal shader setup failed: {e}")

        self.report({"INFO"}, "[AetherBlend] Model imported and processed successfully.")

        ## Post Import Operations 
        head, tail = os.path.split(self.filepath)

        if self.s_post_op_search_cplus:
            c_plus_path = os.path.join(head, "c_plus.txt")
            if os.path.isfile(c_plus_path):
                cplus_content = utils.import_export.read_txt(c_plus_path)
                if cplus_content:
                    armature.aether_cplus.code = cplus_content

        if self.s_post_op_search_cplus and not armature.aether_cplus.code:
            mcdf_path = None
            mcdf_files = utils.import_export.search_for_files(head, (".mcdf",))
            mcdf_path = mcdf_files[0] if mcdf_files else None

            if mcdf_path and os.path.isfile(mcdf_path):
                try:
                    bpy.ops.aether.parse_cplus_from_mcdf(filepath=mcdf_path)
                except Exception as e:
                    self.report({"WARNING"}, f"[AetherBlend] Parsing C+ from MCDF failed: {e}")

        ## Apply C+ code to armature if available
        if self.s_post_op_cplus and armature.aether_cplus.code:
            try:
                bpy.ops.aether.q_apply_cplus_string("EXEC_DEFAULT")
            except Exception as e:
                self.report({"WARNING"}, f"[AetherBlend] Applying C+ code failed: {e}")


        ## Generate rig if enabled 
        if self.s_post_op_generate_rig:
            try:
                bpy.ops.aether.rig_generator_generate_full("EXEC_DEFAULT")
            except Exception as e:
                self.report({"WARNING"}, f"[AetherBlend] Rig generation failed: {e}")



        if temp_dir:
            utils.import_export.pack_from_directory(temp_dir)
            utils.import_export.delete_folder(temp_dir)

        if get_preferences().auto_navigate_tabs == "ON":
            set_active_tab(context, "GENERATE")

        bpy.context.window.cursor_set("DEFAULT")
        return {"FINISHED"}


def apply_pose_to_rest_pose(armature: bpy.types.Object) -> None:
    """Apply a pose track to rest pose, similar to C+ quick apply process."""
    if not armature or armature.type != "ARMATURE":
        print("[AetherBlend] Invalid armature provided.")
        return

    if not armature.animation_data or not armature.animation_data.action:
        print("[AetherBlend] No animation data found on armature.")
        return

    bpy.ops.object.mode_set(mode="OBJECT")
    bpy.context.view_layer.objects.active = armature

    utils.armature.apply_all_as_shapekey(armature, shapekey_name="ImportedPose")
    utils.armature.new_rest_pose(armature)

    bpy.ops.object.mode_set(mode="OBJECT")
    bpy.ops.object.select_all(action="DESELECT")
    bpy.context.view_layer.objects.active = armature

    print("[AetherBlend] Applied pose to rest pose successfully.")


def clear_animation_data(armature: bpy.types.Object) -> None:
    anim_data = armature.animation_data
    if not anim_data:
        print(f"[AetherBlend] Armature {armature.name} has no animation data.")
        return

    try:
        action = anim_data.action
        if action:
            bpy.data.actions.remove(action)
        armature.animation_data_clear()
    except Exception as e:
        print(f"[AetherBlend] Warning: Could not clear '{armature.name}''s animation_data: {e}")


def register() -> None:
    bpy.utils.register_class(AETHER_OT_import_export_import_character)


def unregister() -> None:
    bpy.utils.unregister_class(AETHER_OT_import_export_import_character)
